from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.

class ReportListView(TemplateView):
    template_name = 'reports/reports.html'