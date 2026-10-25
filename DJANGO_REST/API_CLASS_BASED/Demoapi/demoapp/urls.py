from django.urls import path
from demoapp import views

urlpatterns = [
    path('multipleobj', views.multipleobj),
    path('singleobj/<int:id>', views.singleobj),
]