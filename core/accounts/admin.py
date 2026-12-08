from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Profile

# Register your models here.

class ProfileInline(admin.StackedInline):
      model = Profile
      can_delete = False


class CustomUserAdmin(UserAdmin):
      inlines = (ProfileInline,)
      list_display = ('phone_number', 'is_staff', 'is_active')
      ordering = ('phone_number',)
      
      # remove default username field from add/edit forms
      fieldsets = (
            (None, {'fields': ('phone_number', 'password')}),
            ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
      )
      add_fieldsets = (
            (None, {
                  'classes': ('wide',),
                  'fields': ('phone_number', 'password1', 'password2'),
            }),
      )


admin.site.register(User, CustomUserAdmin)
admin.site.register(Profile)
