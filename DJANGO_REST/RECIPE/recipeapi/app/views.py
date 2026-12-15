from django.shortcuts import render
from rest_framework.views import APIView
from app.models import Recipe, Review
from app.serializers import RecipeSerializer,ReviewSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

# Create your views here.
#1.....API view using APIView Class



#non primary key based
#
# class RecipeList(APIView):
#
#
#     def get(self,request):
#             b=Recipe.objects.all()
#             serializer=RecipeSerializer(b,many=True)
#             return Response(serializer.data,status=status.HTTP_200_OK)
#     def post(self,request):
#         serializer=RecipeSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({"msg": "created"},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#

#primary key based



#1. APIView BASED

#
# class RecipeDetail(APIView):
#     def get(self,request,id):
#             b = get_object_or_404(Recipe,id=id)
#             # b=Book.objects.get(id=id)
#             serializer=RecipeSerializer(b)
#             return Response(serializer.data,status=status.HTTP_200_OK)
#
#
#
#
#
#     def post(self,request,id):
#         b = get_object_or_404(Recipe,id=id)
#         # b=Book.objects.get(id=id)
#         serializer=RecipeSerializer(b,data=request.data)    ###b instance aayt add aakye
#         if serializer.is_valid():
#             serializer.save()
#             return Response({"msg": "created"},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#
#
#
#
#
#     def put(self,request,id):
#         b = get_object_or_404(Recipe,id=id)
#         # b = Book.objects.get(id=id)
#         serializer = RecipeSerializer(b, data=request.data)  ###b instance aayt add aakye
#         if serializer.is_valid():
#             serializer.save()
#             return Response({"msg": "created"}, status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
#
#
#     def patch(self, request,id):
#         b = get_object_or_404(Recipe, id=id)
#         # b=Book.objects.get(id=id)
#         serializer=RecipeSerializer(b,data=request.data,partial=True)    ###b instance aayt add aakye
#         if serializer.is_valid():
#             serializer.save()
#             return Response({"msg": "created"},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request,id):
#         b = get_object_or_404(Recipe,id=id)
#         # b=Book.objects.get(id=id)
#         b.delete()
#         return Response({"msg": "deleted"},status=status.HTTP_204_NO_CONTENT)
#
#
#

from rest_framework import generics

from app.permissions import IsOwner


# 2, GENERIC VIEW BASED

#non primary key based

class RecipeList(generics.ListCreateAPIView):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer


# primary key based

class RecipeDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    lookup_url_kwarg = 'id'




#--------SEARCHAPI VIEW------------------



#1 USING APIVIEW


from django.db.models import Q
# class SearchAPIView(APIView):
#     def get(self,request):
#
#         #fetches the keyword from query parameters
#         query=self.request.query_params.get('search')
#
#
#         #reads the data that matches with the keyword from the db table
#         b=Recipe.objects.filter(Q(recipe_name__icontains=query)|Q(mealtype__icontains=query))
#
#         if not b.exists():
#             return Response({'msg':'no result found'},status=status.HTTP_404_NOT_FOUND)
#         #
#         # Queryparams
#         # filter
#         # Qobject
#         # django lookups
#         # fieldname__lookup
#
#         #sends response back to client
#         serializer=RecipeSerializer(b,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)



# 2.... SEARCHAPIVIEW using generics

from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAuthenticated

class SearchAPIView(generics.ListAPIView):
    queryset=Recipe.objects.all()
    serializer_class=RecipeSerializer
    filter_backends = [SearchFilter]
    search_fields = ('recipe_name','ingredients')




#----------REGISTER APIVIEW USING MIXINS-----------------------------
from django.contrib.auth.models import User
from app.serializers import UserSerializer
class RegisterAPIView(generics.CreateAPIView):
    queryset=User.objects.all()
    serializer_class=UserSerializer


#module name should be addded in installed apps..ie..rest_framework.authtoken..if inbuild code used
#-------------LOGINAPI VIEW------------
#________________________________________________LOGIN API VIEW
#written code um ind alland inbuild use cheyyam(used in urls,,inbuilt)
# using this (obtain_auth_token) in main urls
# from rest_framework.authtoken.models import Token
# from django.contrib.auth import get_user_model,authenticate
#

#SETTINGS.PY ILUM..SERIALIZERS.PY LUM CODE EYTHEET UND..FOR ___ PURPOSE


# class LoginAPIView(APIView):
#     #fetches the user data from request its post..
#     def post(self,request):
#         #code that fetches the user data from req
#         usern= request.data.get('username')
#         passw = request.data.get('password')
#         user=authenticate(username=usern,password=passw)
#         # if user exist it returns user object
#         # else it returns none
#         if user:
#             token,created=Token.objects.get_or_create(user=user) #token nbr to token,created=false and... if already created early created=true
#             print(token)
#             print(created)
#             return Response({'token':token.key},status=status.HTTP_200_OK)
#         else:
#             return Response({'message':'Invalid Credentials'},status=status.HTTP_401_UNAUTHORIZED)
#

#instead of writing above code we have inbuild codes-
#in module named auth token(token based module)--so add that module name in settings.py-installed apps-restframework.auth.token
#after that set the path in main url...***login commented to understand
# #_----------------------inbuilt main urls direct use aakyond aan logiapi comment cheythe
#




#------LOGOUT API VIEW-----------
class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated,]
    #this is only for locally
    #if its globally ---write in settings---but it will effect all view
    def get(self,request):
        self.request.user.auth_token.delete()  #delete which ever users token is coming ,to delete that
        return Response({"message": "Logout successful"})

#also need to token auth settings in settings.py
# REST_FRAMEWORK = {
#     'DEFAULT_AUTHENTICATION_CLASSES': [
#         'rest_framework.authentication.TokenAuthentication',
#     ]

#this one...this means the auth method used it token authentication...

#
# class CreateReview(APIView):
#     permission_classes=[IsAuthenticated,]
#     def post(self,request):
#         serializer=ReviewSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(user=request.user)  #user=request.user-->to assign user fro token
#             return Response({'msg':"Review successfully created"},status=status.HTTP_201_CREATED)
#         else:
#             return Response({'msg':serializer.errors},status=status.HTTP_400_BAD_REQUEST)

#using mixins view createreview

from rest_framework import mixins
from app.models import Review

class CreateReview(mixins.CreateModelMixin,generics.GenericAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated,]
    #user-request.user auth tokene user aaki maatana code in mixinsil..
    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)

    def post(self,request):
        return self.create(request)

#recipe id vech filter cheyth idukkum..NBNBNBNBNBNB
class ReadReview(APIView):
    def get(self,request,i): #i represent recipe id
        r=Review.objects.filter(recipe__id=i) # recipe__ -> id or name (bcs its fk field)
        serializer=ReviewSerializer(r,many=True)
        return Response(serializer.data)

#
# class UpdateReview(APIView):
#     permission_classes = [IsAuthenticated,]
#     def put(self,request,i):
#         r=get_object_or_404(Review,id=i)
#         serializer=ReviewSerializer(r,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({"msg":"Created"},status=status.HTTP_201_CREATED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

from app.permissions import IsOwner
class UpdateReview(generics.UpdateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated,IsOwner]
# since using generics we have to use pk as lookup field
