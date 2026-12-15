from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Task(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    task_title= models.CharField(max_length=100)
    task_description=models.CharField(max_length=20)
    task_created=models.DateTimeField(auto_now_add=True)
    task_completed=models.BooleanField(default=False)



