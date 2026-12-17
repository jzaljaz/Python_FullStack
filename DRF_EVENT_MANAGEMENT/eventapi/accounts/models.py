from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class MyUser(AbstractUser):
    role_choices = (('organizer','Organizer'),
                    ('customer','Customer'),)#below
    #(value stored in db,value displayed in djanog form or admin
    role=models.CharField(max_length=50,choices=role_choices,default='customer')
    phone=models.IntegerField(null=True)
    