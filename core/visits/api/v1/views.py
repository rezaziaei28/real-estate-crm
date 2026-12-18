from django.db.models import Q
from rest_framework import viewsets, permissions

from visits.models import Visit
from .serializers import VisitSerializer

class VisitViewSet(viewsets.ModelViewSet):
      serializer_class = VisitSerializer
      permission_classes = [permissions.IsAuthenticated]

      def get_queryset(self):
            queryset = Visit.objects.filter(agent=self.request.user).order_by('-visit_date', '-visit_time')
            
            search = self.request.query_params.get('search')
            status = self.request.query_params.get('status')
            
            if search:
                  queryset = queryset.filter(
                  Q(property__title__icontains=search) |
                  Q(customer__first_name__icontains=search) |
                  Q(customer__last_name__icontains=search)
                  )
            if status:
                  queryset = queryset.filter(status=status)
            
            return queryset