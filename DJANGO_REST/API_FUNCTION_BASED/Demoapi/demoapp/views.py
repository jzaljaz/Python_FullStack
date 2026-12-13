from functools import partial

from django.http import HttpResponse
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse
from rest_framework.response import Response
from demoapp.models import Person
from demoapp.serializers import PersonSerializer

from rest_framework import status


##################################
#below commented one is real
#POSTum use aakya nmk new data add aakan pattum
@api_view(['GET', 'POST'])
def multipleobj(request):
    if(request.method == "POST"):
        serializer = PersonSerializer(data=request.data)
            #creates serialiazer obj for deserialization
            #
        if serializer.is_valid():  # if validation is True
            serializer.save()   #saves data into dbtable
            return Response({'msg': 'created'},status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST) #if any of the key is not right one

    if(request.method == "GET"):
        p = Person.objects.all()
        serializer = PersonSerializer(p, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
##################################

# API VIEW for reading all records

# @api_view(['GET'])
# def multipleobj(request):
#     if(request.method == "GET"):
#         p=Person.objects.all()
#         serializer=PersonSerializer(p, many=True)
#         return Response(serializer.data)


# API VIEW for reading a single record


@api_view(['GET','PUT','PATCH','DELETE'])                #since its get u have to create update fn in serializers.py
def singleobj(request, id):
    if (request.method == "PUT"):   #full updation
        p = Person.objects.get(id=id)
        serializer = PersonSerializer(p,data=request.data)
        if serializer.is_valid():
            serializer.save()   #update()
            return Response({'msg':"updated"},status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


    if(request.method=="DELETE"):
        p = Person.objects.get(id=id)
        p.delete()
        return Response({'msg':'delete'},status=status.HTTP_204_NO_CONTENT)


    if (request.method == "PATCH"): #partial updation
        p = Person.objects.get(id=id)
        serializer = PersonSerializer(p, data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()  # update()
            return Response({'msg': "updated"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if(request.method == "GET"):
        p=Person.objects.get(id=id)
        serializer=PersonSerializer(p)
        return Response(serializer.data)



# # Function based view
#
#
# # http://127.0.0.1:8000/multipleobj - API Endpoint
# @api_view(['GET'])
# def multipleobj(request):
#     #fetch data from db(ORM QUERY)
#     p=Person.objects.all()
#
#     #create a serializer obj passing Queryset
#     serializer=PersonSerializer(p,many=True)
#     print(serializer.data)
#     print(type(serializer.data))
#
#     #Rendering the serialized data into JSON FORMAT (obj passing model ttool)
#     # json_data=JSONRenderer().render(serializer.data)
#     # return HttpResponse(json_data,content-type="application/json")
#     #  if imported Resposne we can directly do the abv 2 line like the below
#     return Response(serializer.data)
#
# # http://127.0.0.1:8000/singleobj - API Endpoint
# def singleobj(request,id):
#     # fetch data from db (ORM query)
#     p = Person.objects.get(id)
#
#     # create a serializer object by passing model object
#     serializer = PersonSerializer(p)
#
#     print(serializer.data)      # dictionary data
#     print(type(serializer.data))
#
#     # Rendering the serialized data into JSON format
#     return Response(serializer.data)