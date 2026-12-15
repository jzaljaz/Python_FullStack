from django.shortcuts import render
from rest_framework.views import APIView
from Books.models import Book
from Books.serializers import BookSerializer
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework import mixins, generics,viewsets
from rest_framework.permissions import IsAuthenticated
# Create your views here.





# #111111111.    fn based





#GET/POST
# class Booklist(APIView):
#     def get(self,request):
#         b=Book.objects.all()
#         serializer=BookSerializer(b,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     def post(self,request):
#         serializer=BookSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({"msg": "created"},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#
#
#
#
# #GET/PUT/POST/DELETE
# class BookDetail(APIView):
#     def get(self,request,id):
#         b = get_object_or_404(Book,id=id)
#         # b=Book.objects.get(id=id)
#         serializer=BookSerializer(b)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#
#
#
#
#
#     def post(self,request,id):
#         b = get_object_or_404(Book,id=id)
#         # b=Book.objects.get(id=id)
#         serializer=BookSerializer(b,data=request.data)    ###b instance aayt add aakye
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
#         b = get_object_or_404(Book,id=id)
#         # b = Book.objects.get(id=id)
#         serializer = BookSerializer(b, data=request.data)  ###b instance aayt add aakye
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
#         b = get_object_or_404(Book, id=id)
#         # b=Book.objects.get(id=id)
#         serializer=BookSerializer(b,data=request.data,partial=True)    ###b instance aayt add aakye
#         if serializer.is_valid():
#             serializer.save()
#             return Response({"msg": "created"},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request,id):
#         b = get_object_or_404(Book,id=id)
#         # b=Book.objects.get(id=id)
#         b.delete()
#         return Response({"msg": "deleted"},status=status.HTTP_204_NO_CONTENT)



# 222222222.using mixins class
# class Booklist(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer
#     def get(self,request):
#         return self.list(request)        #list,-->all records
#     def post(self,request):
#         return self.create(request)
#
#
#
# class BookDetail(mixins.ListModelMixin,mixins.CreateModelMixin,mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer
#     def get(self, request, pk):
#         return self.retrieve(request, pk)       #retreive,-->pk record only
#
#     def post(self, request, pk):
#         return self.create(request, pk)
#
#     def put(self,request,pk):
#         return self.update(request,pk)
#
#     def patch(self,request,pk):
#         return self.partial_update(request,pk)
#
#     def delete(self,request,pk):
#         return self.destroy(request,pk)




# 33333333.using generic views
# class Booklist(generics.ListCreateAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer
#
#
#
# class BookDetail(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer




#444444444. using viewsets
class BookList(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated,]
    queryset = Book.objects.all()
    serializer_class = BookSerializer




#SEARCHAPIVIEW----------------------------------


# from django.db.models import Q
# class SearchAPIView(APIView):
#     def get(self,request):
#
#         #fetches the keyword from query parameters
#         query=self.request.query_params.get('search')
#
#
#         #reads the data that matches with the keyword from the db table
#         b=Book.objects.filter(Q(title__icontains=query)|Q(author__icontains=query)|Q(price__icontains=query)|Q(price__icontains=query) |Q(pages__icontains=query)|Q(language__icontains=query))
#
#         #sends response back to client
#         serializer=BookSerializer(b,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#
#
# #SEARCHAPIVIEW using generics
from rest_framework.filters import SearchFilter
# class SearchAPIView(generics.ListAPIView):
#     queryset=Book.objects.all()
#     serializer_class=BookSerializer
#     filter_backends = [SearchFilter]
#     search_fields = ('title', 'author', 'price', 'pages', 'language')



# #SEARCHAPIVIEW using mixins
class SearchAPIView(mixins.ListModelMixin,generics.GenericAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    filter_backends = [SearchFilter]  #*****
    search_fields = ('title', 'author', 'price', 'pages', 'language')   #******
    def get(self,request):
        return self.list(request)


from Books.serializers import UserSerializer
#creating a new User account
class RegisterAPIView(APIView):
    def post(self,request):
        serializer=UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'created user acnt succesfullly'},status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


#using mixins
# from django.contrib.auth.models import User
# class RegisterAPIView(mixins.CreateModelMixin,generics.GenericAPIView):
#     queryset=Book.objects.all()
#     serializer_class=UserSerializer
#     def post(self,request):
#         return self.create(request)


#using genericapi views

# class RegisterAPIView(generics.CreateAPIView):
#     queryset=User.objects.all()
#     serializer_class=UserSerializer





#________________________________________________LOGIN API VIEW
#written code um ind alland inbuild use cheyyam(used in urls,,inbuilt)
# using this (obtain_auth_token) in main urls
# from rest_framework.authtoken.models import Token
# from django.contrib.auth import get_user_model,authenticate
#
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


#_----------------------inbuilt urls direct use aakyond aan logiapi comment cheythe


class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated,]
    def get(self,request):
        self.request.user.auth_token.delete()  #delete which ever users token is coming ,to delete that
        return Response({'msg':'logout succesfull'},status=status.HTTP_200_OK)