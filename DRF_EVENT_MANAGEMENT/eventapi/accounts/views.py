from django.shortcuts import render


# Create your views here.
from rest_framework import viewsets,status
from accounts.models import MyUser
from accounts.serializers import UserModelSerializer
#Register APIView
class RegisterAPI(viewsets.ModelViewSet):
    queryset = MyUser.objects.all()
    serializer_class = UserModelSerializer


from rest_framework.authtoken.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
class LogoutAPI(APIView):
    permission_classes = (IsAuthenticated,)
    def get(self,request):
        self.request.user.auth_token.delete()
        return Response({"msg":"Logout Successfull"},status=status.HTTP_200_OK)