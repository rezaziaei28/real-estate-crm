from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count
from django.db.models.functions import TruncMonth
from datetime import datetime, timedelta

from properties.models import Property
from customers.models import Customer
from visits.models import Visit


class ReportStatsView(APIView):
      permission_classes = [IsAuthenticated]

      def get(self, request):
            user = request.user
            six_months_ago = datetime.now() - timedelta(days=180)

            return Response({
                  'total_properties': Property.objects.filter(agent=user, is_active=True).count(),
                  'total_customers': Customer.objects.filter(agent=user).count(),
                  'total_visits': Visit.objects.filter(agent=user).count(),
                  'properties_by_month': list(
                  Property.objects.filter(agent=user, created_at__gte=six_months_ago)
                        .annotate(month=TruncMonth('created_at'))
                        .values('month')
                        .annotate(count=Count('id'))
                        .order_by('month')
                  ),
                  'visits_by_month': list(
                        Visit.objects.filter(agent=user, created_at__gte=six_months_ago)
                        .annotate(month=TruncMonth('created_at'))
                        .values('month')
                        .annotate(count=Count('id'))
                        .order_by('month')
                  ),
            })