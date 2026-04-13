from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='movie/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('search/', views.search_movies, name='search_movies'),
    path('watchlist/', views.watchlist, name='watchlist'),
    path('remove/', views.remove_movie, name='remove_movie'),
    path('add-to-list/', views.add_to_list, name='add_to_list'),
    path('change-status/', views.change_status, name='change_status'),
    path('watched/', views.watched, name='watched'),
    path('recommend/', views.recommend, name='recommend'),
]