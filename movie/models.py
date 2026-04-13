from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    release_year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.title


class UserMovie(models.Model):
    STATUS_CHOICES = [
        ('watched', 'Watched'),
        ('watchlist', 'Watchlist'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.user.username} - {self.movie.title} ({self.status})"
    
from django.db import models
from django.contrib.auth.models import User

class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    release_year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.title


class UserMovie(models.Model):
    STATUS_CHOICES = [
        ('watchlist', 'Watchlist'),
        ('watched', 'Watched'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=255)
    tmdb_id = models.IntegerField()
    poster = models.URLField(blank=True)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.user.username} - {self.title} ({self.status})"