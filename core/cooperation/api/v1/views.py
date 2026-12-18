from django.db.models import Q
from rest_framework import viewsets, permissions

from cooperation.models import CooperationRequest
from .serializers import CooperationRequestSerializer

class CooperationRequestViewSet(viewsets.ModelViewSet):
      serializer_class = CooperationRequestSerializer
      permission_classes = [permissions.IsAuthenticated]

      def get_queryset(self):
            # user can see both sent and received requests
            queryset = CooperationRequest.objects.filter(
                  Q(requester=self.request.user) | Q(owner=self.request.user)
            ).order_by('-created_at')
            
            search = self.request.query_params.get('search')
            status = self.request.query_params.get('status')
            
            if search:
                  queryset = queryset.filter(
                  Q(property__title__icontains=search) |
                  Q(property__address__icontains=search)
                  )
            if status:
                  queryset = queryset.filter(status=status)
            
            return queryset