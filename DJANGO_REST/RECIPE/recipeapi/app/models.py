from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Recipe(models.Model):
     recipe_name=models.CharField(max_length=20)
     ingredients=models.CharField(max_length=20)
     instructions=models.TextField()
     cuisine=models.CharField(max_length=20)
     mealtype=models.CharField(max_length=20)
     image=models.ImageField(upload_to='media')
     def __str__(self):
        return self.recipe_name
class Review(models.Model):
     rating=models.IntegerField(default=0)
     comments=models.CharField(max_length=20)
     recipe=models.ForeignKey(Recipe,on_delete=models.CASCADE)
     user=models.ForeignKey(User,on_delete=models.CASCADE)
     created=models.DateTimeField(auto_now_add=True)
