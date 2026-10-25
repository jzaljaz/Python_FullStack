from rest_framework import serializers
from Books.models import Book


#serialization and deserialization aan purpose


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=Book
        fileds="__all__"