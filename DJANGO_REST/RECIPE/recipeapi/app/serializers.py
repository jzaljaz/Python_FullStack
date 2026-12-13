from rest_framework import serializers
from .models import Recipe, Review
from django.core.mail import send_mail

class RecipeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recipe
        fields = '__all__'


from django.contrib.auth.models import User
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','password','email','first_name','last_name']


#to save as encrypted form-create fn
    def create(self, validated_data):
        u = User.objects.create_user(**validated_data)

        send_mail(
            "Registration confirmation",
            "Your account has been created!",
            "jazaljaz99@gmail.com",
            [u.email],
            fail_silently=True
        )
        return u



class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'
        read_only_fields = ['user',]