from django.contrib import admin

from .models import Visit
# Register your models here.

@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
      list_display = ('property', 'customer', 'visit_date', 'visit_time', 'status')
      list_filter = ('status', 'visit_date')
      search_fields = ('property__title', 'customer__last_name')