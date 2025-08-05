from django.shortcuts import render
from rest_framework.response import Response
from . models import Inbox
from . serializers import InboxSerializer

from rest_framework import generics

class InboxCreateAPIView(generics.ListCreateAPIView):
    queryset = Inbox.objects.all()
    serializer_class = InboxSerializer

    def perform_create(self, serializer):
        serializer.save()

class InboxDetailAPIView(generics.RetrieveAPIView):
    queryset = Inbox.objects.all()
    serializer_class = InboxSerializer

class InboxDestroyAPIView(generics.DestroyAPIView):
    queryset = Inbox.objects.all()
    serializer_class = InboxSerializer
    lookup_field = 'pk'

    def perform_destroy(self, instance):
        super().perform_destroy(instance)
