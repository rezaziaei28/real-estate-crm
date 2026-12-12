from django.urls import path
from .views import VisitListView

app_name = 'visits'

urlpatterns = [
      path('', VisitListView.as_view(), name='visit_list'),
]