from django.shortcuts import render
# Create your views here.
#create events (by organiser only)
#read events    (by all)
#read a specific event (by all)
#update event (by organiser only)
#delete event (by organiser only)


from events.permissions import IsOrganizerOrReadOnly

from rest_framework import viewsets
from events.models import Event
from events.serializers import EventModelSerializer


class EventView(viewsets.ModelViewSet):
    #non primary key
    permission_classes = (IsOrganizerOrReadOnly,)
    queryset=Event.objects.all()
    serializer_class=EventModelSerializer

    def perform_create(self, serializer):
        return serializer.save(organizer=self.request.user)
