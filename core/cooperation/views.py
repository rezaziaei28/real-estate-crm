from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

class CooperationListView(LoginRequiredMixin, TemplateView):
    template_name = 'cooperation/cooperation.html'
    login_url = 'accounts:login_page'

class CooperationFormView(LoginRequiredMixin, TemplateView):
    template_name = 'cooperation/cooperation_form.html'
    login_url = 'accounts:login_page'