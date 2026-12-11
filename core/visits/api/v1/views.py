from rest_framework import viewsets, permissions
from visits.models import Visit

from .serializers import VisitSerializer


class VisitViewSet(viewsets.ModelViewSet):
      serializer_class = VisitSerializer
      permission_classes = [permissions.IsAuthenticated]

      def get_queryset(self):
            return Visit.objects.filter(agent=self.request.user).order_by('-visit_date', '-visit_time')