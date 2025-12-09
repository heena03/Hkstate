# main/api.py
from rest_framework import viewsets, permissions
from .models import Project, Client, Contact, Subscriber
from .serializers import (
    ProjectSerializer, ClientSerializer,
    ContactSerializer, SubscriberSerializer
)
# For the assignment, listing and creation are public; deletion/edit requires admin.
class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.order_by('-created_at')
    serializer_class = ProjectSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.order_by('-created_at')
    serializer_class = ClientSerializer
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]

class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.order_by('-created_at')
    serializer_class = ContactSerializer
    def get_permissions(self):
        if self.action in ['list', 'retrieve', 'destroy']:
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]

class SubscriberViewSet(viewsets.ModelViewSet):
    queryset = Subscriber.objects.order_by('-created_at')
    serializer_class = SubscriberSerializer
    def get_permissions(self):
        if self.action in ['list', 'retrieve', 'destroy']:
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]
