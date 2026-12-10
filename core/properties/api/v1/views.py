from rest_framework import viewsets, permissions
from properties.models import Property

from .serializers import PropertySerializer


class PropertyViewSet(viewsets.ModelViewSet):
      serializer_class = PropertySerializer
      permission_classes = [permissions.IsAuthenticated]

      def get_queryset(self):
            # Agents only see their own properties
            return Property.objects.filter(agent=self.request.user).order_by('-created_at')