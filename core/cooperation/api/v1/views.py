from django.db.models import Q
from rest_framework import viewsets, permissions

from cooperation.models import CooperationRequest
from .serializers import CooperationRequestSerializer


class CooperationRequestViewSet(viewsets.ModelViewSet):
      serializer_class = CooperationRequestSerializer
      permission_classes = [permissions.IsAuthenticated]

      def get_queryset(self):
            # user can see both sent and received requests
            return CooperationRequest.objects.filter(
                  Q(requester=self.request.user) | Q(owner=self.request.user)
            ).order_by('-created_at')