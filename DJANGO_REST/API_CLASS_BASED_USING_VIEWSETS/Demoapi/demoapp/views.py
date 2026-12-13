from functools import partial

from django.http import HttpResponse
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse
from rest_framework.response import Response
from demoapp.models import Person
from demoapp.serializers import PersonModelSerializer

from rest_framework import status


# #API View for
#
#
# #Non Primary key based
# #Reading all records
# #Creating a new record
#
#
# class Multipleobj(APIView):
#     def get(self,request):
#         p=Person.objects.all()
#         serializer=PersonModelSerializer(p,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#
#
#     def post(self,request):
#         serializer=PersonModelSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'msg':'created'},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#
#
#
# #primary key based
# #Reading a specific record(get,id)
# #Updating a specific record(get,id)
# #Deleting a specific record(get,id)
#
# #http:127..../singleobj/id
# #
# class Singleobj(APIView):
#     def get(self,request,id):
#         p=Person.objects.get(id=id)   #p=get_object_or_404(Person,id=id)
#         serializer=PersonModelSerializer(p)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#
#
#
#     def put(self,request,id):
#         p = Person.objects.get(id=id)      #p=get_object_or_404(Person,id=id)
#         serializer = PersonModelSerializer(p, data=request.data)
#
#         if serializer.is_valid():
#             serializer.save()  # update()
#             return Response({'msg': "updated"}, status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
#     def patch(self,request,id):
#         p = Person.objects.get(id=id)                #p=get_object_or_404(Person,id=id)
#         serializer = PersonModelSerializer(p, data=request.data, partial=True)
#         if serializer.is_valid():
#             serializer.save()  # update()
#             return Response({'msg': "updated"}, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
#     def delete(self,request,id):
#         p = Person.objects.get(id=id)            #p=get_object_or_404(Person,id=id)
#         p.delete()
#         return Response({'msg': "Record is deleted"}, status=status.HTTP_204_NO_CONTENT)
#
#
#
# #MIXIN BASED
#
# from rest_framework import mixins,generics
# # class Multipleobj(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
# #     queryset=Person.objects.all()
# #     serializer_class=PersonModelSerializer
# #     def get(self,request):
# #         return self.list(request)
# #     def post(self,request):
# #         return self.create(request)
#
# #
# # class Singleobj(mixins.RetrieveModelMixin,mixins,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
# #
# #     queryset = Person.objects.all()
# #     serializer_class = PersonModelSerializer
# #
# #     def get(self,request,id):
# #         return self.retrieve(request,id)
# #     def put(self,request):
# #         return self.update(request,id)
# #     def patch(self,request):                      #NB
# #         return self.partialupdate(request,id)   #NB
# #     def delete(self,request):
# #         return self.destroy(request,id)
#
#
#
#
#
#
#
# #GENERICS BASED
# class Multipleobj(generics.ListCreateAPIView):
#     queryset = Person.objects.all()
#     serializer_class = PersonModelSerializer
#
#
# class Singleobj(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Person.objects.all()
#     serializer_class = PersonModelSerializer
#     lookup_field = 'id'
#
#



from rest_framework import viewsets
from demoapp.models import Person
from demoapp.serializers import PersonModelSerializer





class PersonView(viewsets.ModelViewSet):
    queryset=Person.objects.all()
    serializer_class=PersonModelSerializer
