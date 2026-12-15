from django.shortcuts import render
from rest_framework import generics

from app.models import Task
from app.serializer import TaskModelSerailizer


# Create your views here.

class TaskList(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskModelSerailizer

