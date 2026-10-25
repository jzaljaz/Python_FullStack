from rest_framework import serializers
from Books.models import Book


#serialization and deserialization aan purpose


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=Book
        fields="__all__"


from django.contrib.auth.models import User

# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model=User
#         fields=['username','password','email','first_name','last_name']
#
# #to save as encrypted form
#     def create(self,validated_data):
#         return User.objects.create_user(**validated_data) #default aayt create ullu but create user kodthaala password encryption aavullu

#custom 4th step
#commented above
#editing below
from Books.models import MyUser
from django.core.mail import send_mail
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=MyUser
        fields=['username','password','email','first_name','last_name','phone','place']

#to save as encrypted form

    def create(self, validated_data):
        u = MyUser.objects.create_user(**validated_data)

        send_mail(
            "Registration confirmation",
            "Your account has been created!",
            "jazaljaz99@gmail.com",
            [u.email],
            fail_silently=False
        )
        return u