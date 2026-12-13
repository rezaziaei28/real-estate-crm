"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions

# Swagger imports
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="MalekFlow API",
        default_version='v1',
        description="API for MalekFlow Real Estate CRM",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


urlpatterns = [
    path('admin/', admin.site.urls),
    
    
    # Web pages (HTML views)
    path('', include('properties.urls')),  # Home page (Properties Index)
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('customers/', include('customers.urls')),
    path('visits/', include('visits.urls')),
    path('cooperation/', include('cooperation.urls')),
    path('reports/', include('reports.urls')),
    
    # properties api
    path('api/v1/properties/', include('properties.api.v1.urls')),

    # customers api
    path('api/v1/customers/', include('customers.api.v1.urls')),

    # visits api
    path('api/v1/visits/', include('visits.api.v1.urls')),

    # cooperation api
    path('api/v1/cooperation/', include('cooperation.api.v1.urls')),
    
    # Swagger
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)