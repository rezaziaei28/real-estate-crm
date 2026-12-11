from django.contrib import admin

from .models import CooperationRequest
# Register your models here.

@admin.register(CooperationRequest)
class CooperationRequestAdmin(admin.ModelAdmin):
      list_display = ('property', 'requester', 'owner', 'status', 'created_at')
      list_filter = ('status',)