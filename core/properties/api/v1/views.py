from rest_framework import viewsets, permissions
from django.db.models import Q

from .serializers import PropertySerializer
from properties.models import Property

class PropertyViewSet(viewsets.ModelViewSet):
      serializer_class = PropertySerializer
      permission_classes = [permissions.IsAuthenticated]

      def get_queryset(self):
            queryset = Property.objects.filter(agent=self.request.user).order_by('-created_at')
            
            search = self.request.query_params.get('search')
            deal_type = self.request.query_params.get('deal_type')
            property_type = self.request.query_params.get('property_type')
            
            if search:
                  queryset = queryset.filter(
                  Q(title__icontains=search) |
                  Q(address__icontains=search)
                  )
            if deal_type:
                  queryset = queryset.filter(deal_type=deal_type)
            if property_type:
                  queryset = queryset.filter(property_type=property_type)
            
            return queryset