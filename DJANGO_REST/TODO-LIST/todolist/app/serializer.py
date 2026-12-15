from app.models import Task
from rest_framework import serializers

class TaskModelSerailizer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'