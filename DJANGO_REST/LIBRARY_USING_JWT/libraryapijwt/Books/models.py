from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=30)
    author = models.CharField(max_length=30)
    price = models.IntegerField()
    pages = models.IntegerField()
    language = models.CharField(max_length=30)

    image=models.ImageField(upload_to='images')
#custom--1st  step


#extends the above class(abstract)

from django.contrib.auth.models import AbstractUser
class MyUser(AbstractUser):
    phone=models.IntegerField(null=True)
    place=models.CharField(max_length=30,null=True) #field empty aayalum no error

