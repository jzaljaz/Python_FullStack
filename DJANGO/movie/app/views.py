from django.shortcuts import render

# Create your views here.
# def movielist(request):
#     return render(request,"movielist.html",{})
# def addmovie(request):
#     return render(request,"addmovie.html",{})
from django.views import View
from app.models import Movie

class MovieList(View):
    def get(self,request):
        #ORM QUERY
        m=Movie.objects.all()
        context={'movies':m}
        return render(request,"movielist.html",context)
class AddMovie(View):
    def get(self,request):
        return render(request,"addmovie.html",)