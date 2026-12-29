from django.shortcuts import render
from rest_framework import generics
from bookings.serializers import  BookingModelSerializer
# Create your views here.
from rest_framework import permissions
from bookings.models import Booking

from bookings.permissions import IsCustomerOnly

#----------1st basic :APIView class----------------


# class BookingsAPI(APIView):
#     def post(self,request):
#         permission_classes=[IsCustomerOnly]
#         serializer = BookingModelSerializer(data=request.data)
#         if serializer.is_valid():
#             #!!!!code we right based on this prgrm logic
#             event=serializer.validated_data['event']
#             seat=serializer.validated_data['seats']
#             amount=event.price*seats
#             u=request.user
#             serializer.save(user=u,amount=amount)





class BookingAPI(generics.CreateAPIView):
    permission_classes = [IsCustomerOnly]
    queryset=Booking.objects.all()
    serializer_class=BookingModelSerializer
    def perform_create(self,serializer):
        event = serializer.validated_data['event']  #event object
        seats = serializer.validated_data['seats']
        amount = event.price * seats
        u = self.request.user #current logged user
        serializer.save(user=u,amount=amount)

