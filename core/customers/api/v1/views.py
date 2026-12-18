from django.db.models import Q
from rest_framework import viewsets, permissions

from customers.models import Customer
from .serializers import CustomerSerializer

class CustomerViewSet(viewsets.ModelViewSet):
      serializer_class = CustomerSerializer
      permission_classes = [permissions.IsAuthenticated]

      def get_queryset(self):
            queryset = Customer.objects.filter(agent=self.request.user).order_by('-created_at')
            
            search = self.request.query_params.get('search')
            customer_type = self.request.query_params.get('customer_type')
            status = self.request.query_params.get('status')
            
            if search:
                  queryset = queryset.filter(
                  Q(first_name__icontains=search) |
                  Q(last_name__icontains=search) |
                  Q(phone_number__icontains=search)
                  )
            if customer_type:
                  queryset = queryset.filter(customer_type=customer_type)
            if status:
                  queryset = queryset.filter(status=status)
            
            return queryset

