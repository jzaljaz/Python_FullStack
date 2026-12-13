from django.shortcuts import render
from books.models import Book
# Create your views here.
def home(request):
    return render(request,"home.html",{})
def addbook(request):
    return render(request,"addbook.html",{})
def viewbook(request):
    b=Book.objects.all()
    context={'books':b}
    return render(request,'viewbook.html',context)
    return render(request,"viewbook.html",{})