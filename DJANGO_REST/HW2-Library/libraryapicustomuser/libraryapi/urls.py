"""
URL configuration for libraryapi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from Books import views
from rest_framework.routers import DefaultRouter,SimpleRouter
#
# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', include('Books.urls')),
# ]

#*****************
#viewset cheyyumbo main url change aakum
#router class vech aakm

router = DefaultRouter()
router.register('booklist', views.BookList)
####**********




#to automatically creating user acnt
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),  #####change here
    path('search', views.SearchAPIView.as_view()),
    path('register', views.RegisterAPIView.as_view()),
    # path('login', views.LoginAPIView.as_view()),
    #importing that an adding the flwng can make direct without writing code
    path('login', obtain_auth_token),
    path('logout', views.LogoutAPIView.as_view()),
]