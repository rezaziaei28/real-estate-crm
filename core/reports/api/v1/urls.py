from django.urls import path

from .views import ReportStatsView

app_name = 'reports_api_v1'

urlpatterns = [
    path('stats/', ReportStatsView.as_view(), name='report_stats'),
]
