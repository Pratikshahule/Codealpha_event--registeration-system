from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User

from .models import Event, Registration
from .serializers import (
    EventSerializer,
    RegistrationSerializer
)

@api_view(['GET'])
def event_list(request):

    events = Event.objects.all()
    serializer = EventSerializer(events, many=True)

    return Response(serializer.data)


@api_view(['GET'])
def event_detail(request, pk):

    event = Event.objects.get(id=pk)
    serializer = EventSerializer(event)

    return Response(serializer.data)


@api_view(['POST'])
def register_event(request, pk):

    user = User.objects.first()

    event = Event.objects.get(id=pk)

    registration, created = Registration.objects.get_or_create(
        user=user,
        event=event
    )

    serializer = RegistrationSerializer(registration)

    return Response(serializer.data)


@api_view(['GET'])
def my_registrations(request):

    user = User.objects.first()

    registrations = Registration.objects.filter(
        user=user
    )

    serializer = RegistrationSerializer(
        registrations,
        many=True
    )

    return Response(serializer.data)


@api_view(['DELETE'])
def cancel_registration(request, reg_id):

    registration = Registration.objects.get(
        id=reg_id
    )

    registration.delete()

    return Response({
        "message": "Registration cancelled"
    })