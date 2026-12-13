from rest_framework import serializers
from Books.models import Book


#serialization and deserialization aan purpose


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=Book
        fields="__all__"


from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','password','email','first_name','last_name']

#to save as encrypted form
    def create(self,validated_data):
        return User.objects.create_user(**validated_data) #default aayt create ullu but create user kodthaala password encryption aavullu
