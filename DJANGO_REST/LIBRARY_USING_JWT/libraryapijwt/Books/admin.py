from django.contrib import admin
from Books.models import Book,MyUser
# Register your models here.
admin.site.register(Book)

#custom--2nd  step
admin.site.register(MyUser)