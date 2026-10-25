from django.db import models

# Create your models here.

class Person(models.Model):
    name = models.CharField(max_length=40)
    age = models.IntegerField()
    place = models.CharField(max_length=40)
    image=models.ImageField(upload_to="images",null=True)

    def __str__(self):
        return self  .name