from django.urls import path, include
from .views import VisitListView

app_name = 'visits'

urlpatterns = [
      path('', VisitListView.as_view(), name='visit_list'),

      # API v1
      path('api/v1/visits/', include('visits.api.v1.urls')),

]