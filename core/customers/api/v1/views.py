from rest_framework import viewsets, permissions

from customers.models import Customer
from .serializers import CustomerSerializer


class CustomerViewSet(viewsets.ModelViewSet):
      serializer_class = CustomerSerializer
      permission_classes = [permissions.IsAuthenticated]

      def get_queryset(self):
            return Customer.objects.filter(agent=self.request.user).order_by('-created_at')