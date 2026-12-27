from django.db.models import Q
from rest_framework import viewsets, permissions

from cooperation.models import CooperationRequest
from .serializers import CooperationRequestSerializer


class CooperationBaseViewSet(viewsets.ModelViewSet):
      permission_classes = [permissions.IsAuthenticated]

      def get_queryset(self):
            queryset = CooperationRequest.objects.all().order_by('-created_at')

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


class CooperationRequestViewSet(CooperationBaseViewSet):
      serializer_class = CooperationRequestSerializer