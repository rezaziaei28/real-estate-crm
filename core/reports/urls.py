from django.urls import path, include
from .views import ReportListView

app_name = 'reports'

urlpatterns = [
      path('', ReportListView.as_view(), name='report_list'),

      # api
      path('api/v1/', include('reports.api.v1.urls')),

]