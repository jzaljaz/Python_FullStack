from rest_framework import serializers

from demoapp.models import Person
# class PersonSerializer(serializers.Serializer):
#     name = serializers.CharField(max_length=40)
#     age = serializers.IntegerField()
#     place = serializers.CharField(max_length=40)
#
#
#     def create(self,validated_data):
#         # p=Person.objects.create(name=validated_data['name'],
#         #                         age=validated_data['age'],
#         #                         place=validated_data['place'])
#         p = Person.objects.create(**validated_data)
#         return p
#     def update(self,p,validated_data):
#         p.name=validated_data.get('name',p.name)
#         p.age=validated_data.get('age',p.age)
#         p.place=validated_data.get('place', p.place)
#         p.save()
#         return p


    #MODEL SERIALIZER

class PersonModelSerializer(serializers.ModelSerializer):
    class Meta:
        model=Person
        fields="__all__" # OR "['name','age']
        #or exclude=['place'] no data passage / doesnt contain place