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
# from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt import views as jwt_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),  #####change here
    path('search', views.SearchAPIView.as_view()),
    path('register', views.RegisterAPIView.as_view()),
    # path('login', views.LoginAPIView.as_view()),
    #importing that an adding the flwng can make direct without writing code
    #path('login', obtain_auth_token),
    #commented above for learning jwt
    #new jwt token below
    path('login',
         jwt_views.TokenObtainPairView.as_view(),
         name ='token_obtain_pair'),
    path('api/token/refresh/',
         jwt_views.TokenRefreshView.as_view(),
         name ='token_refresh'),
# REFRESH TOKEN USED WHEN ACCESS TOKEN EXPIRE AAY POI KAINJAAL
#((api/token/refresh/))->USE BODY->KEY AS refresh and VALUE AS refreshtoken obtained when login
# SO WE WILL GET A NEW TOKEN
    #THATS FOR SECOND VIEW ((api/token/refresh/))IS




    path('logout', views.LogoutAPIView.as_view()),
]