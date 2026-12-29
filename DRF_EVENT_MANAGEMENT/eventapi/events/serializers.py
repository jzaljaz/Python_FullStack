from events.models import Event
from rest_framework import serializers

class EventModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = "__all__"
        read_only_fields = ["organizer","created_at"]
