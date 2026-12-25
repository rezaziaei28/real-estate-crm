from django.urls import path, include
from .views import VisitListView, VisitFormView

app_name = 'visits'

urlpatterns = [
      path('', VisitListView.as_view(), name='visit_list'),
      path('add/', VisitFormView.as_view(), name='visit_add'),

      # API v1
      path('api/v1/', include('visits.api.v1.urls')),

]