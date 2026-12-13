from django.db import models

# Create your models here.
class Movie(models.Model):
    movie_name=models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    language = models.CharField(max_length=100)
    year = models.IntegerField()
    director = models.CharField(max_length=100)
    image=models.ImageField(upload_to='images')
    def __str__(self):
        return self.movie_name