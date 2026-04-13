from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
import os

TMDB_API_KEY = os.getenv("TMDB_API_KEY")

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
        else:
            print(form.errors)  # keep this for debug

    else:
        form = UserCreationForm()

    return render(request, "movie/signup.html", {"form": form})


@login_required
def home(request):
    return render(request, "movie/home.html")

import requests
from django.shortcuts import render

def search_movies(request):
    query = request.GET.get('q')
    movies = []

    if query:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={query}"
        response = requests.get(url)
        data = response.json()

        movies = data.get('results', [])

    return render(request, "movie/search.html", {"movies": movies})

from .models import UserMovie

@login_required
def watchlist(request):
    movies = UserMovie.objects.filter(user=request.user, status='watchlist')
    return render(request, "movie/watchlist.html", {"movies": movies})

from django.views.decorators.http import require_POST

@require_POST
@login_required
def remove_movie(request):
    movie_id = request.POST.get("id")

    UserMovie.objects.filter(id=movie_id, user=request.user).delete()

    return redirect("watchlist")

@require_POST
@login_required
def add_to_list(request):
    title = request.POST.get("title")
    tmdb_id = request.POST.get("tmdb_id")
    poster = request.POST.get("poster")
    status = request.POST.get("status")

    UserMovie.objects.get_or_create(
        user=request.user,
        tmdb_id=tmdb_id,
        defaults={
            "title": title,
            "poster": poster,
            "status": status
        }
    )

    return redirect("search_movies")

@require_POST
@login_required
def change_status(request):
    movie_id = request.POST.get("id")
    new_status = request.POST.get("status")

    movie = UserMovie.objects.get(id=movie_id, user=request.user)
    movie.status = new_status
    movie.save()

    return redirect("watchlist")

@login_required
def watched(request):
    movies = UserMovie.objects.filter(user=request.user, status='watched')
    return render(request, "movie/watched.html", {"movies": movies})

from .ai_agent import get_movie_recommendations

@login_required
def recommend(request):
    recommendations = None
    movie_list = []

    if request.method == "POST":
        mood = request.POST.get("mood")

        watchlist = UserMovie.objects.filter(user=request.user)

        result = get_movie_recommendations(watchlist, mood)

        
        movie_list = [m.strip() for m in result.split(",")]

    return render(request, "movie/recommend.html", {
        "movie_list": movie_list
    })