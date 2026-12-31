from django.shortcuts import render, redirect
from django.views.generic import TemplateView

# Create your views here.

class LoginView(TemplateView):
    template_name = 'accounts/login.html'

class SettingsView(TemplateView):
    template_name = 'accounts/settings.html'

class VerifyView(TemplateView):
    template_name = 'accounts/verify.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['phone'] = self.request.GET.get('phone', '')
        return context

class RegisterView(TemplateView):
    template_name = 'accounts/register.html'


class LogoutRedirectView(TemplateView):
      def get(self, request):
            response = redirect('accounts:login_page')
            response.delete_cookie('access_token')
            response.delete_cookie('refresh_token')
            return response
      