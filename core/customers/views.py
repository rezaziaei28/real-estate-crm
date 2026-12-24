from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.
class CustomerListView(LoginRequiredMixin, TemplateView):
    template_name = 'customers/customers.html'
    login_url = 'accounts:login_page'

class CustomerFormView(LoginRequiredMixin, TemplateView):
    template_name = 'customers/customer_form.html'
    login_url = 'accounts:login_page'