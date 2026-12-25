from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

class VisitListView(LoginRequiredMixin, TemplateView):
      template_name = 'visits/visits.html'
      login_url = 'accounts:login_page'

class VisitFormView(LoginRequiredMixin, TemplateView):
    template_name = 'visits/visit_form.html'
    login_url = 'accounts:login_page'