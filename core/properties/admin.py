from django.contrib import admin

from .models import Property, PropertyImage
# Register your models here.


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'agent', 'deal_type', 'price', 'is_active')
    list_filter = ('deal_type', 'property_type', 'is_active')
    search_fields = ('title', 'address')


admin.site.register(PropertyImage)