from django.db import models
from django.contrib.auth.models import User

class Movie(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    price = models.IntegerField()
    description = models.TextField()
    # Remove the single image field since we'll use multiple images
    # image = models.ImageField(upload_to='movie_images/')
    
    # Explicitly defining the objects manager to help static analyzers
    objects = models.Manager()

    def __str__(self):
        return str(self.id) + ' - ' + str(self.name)

class MovieImage(models.Model):
    movie = models.ForeignKey(Movie, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='movie_images/')
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Explicitly defining the objects manager to help static analyzers
    objects = models.Manager()

    def __str__(self):
        return f"{self.movie.name} - Image {self.pk}"

class Review(models.Model):
    id = models.AutoField(primary_key=True)
    comment = models.CharField(max_length=255)
    date = models.DateTimeField(auto_now_add=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # Explicitly defining the objects manager to help static analyzers
    objects = models.Manager()
    
    def __str__(self):
        return str(self.id) + ' - ' + self.movie.name