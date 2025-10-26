"""
URL configuration for xxx-server project.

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
from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import (SpectacularAPIView, SpectacularJSONAPIView,
                                   SpectacularRedocView,
                                   SpectacularYAMLAPIView)

urlpatterns = [
    path('swagger/schema/', SpectacularAPIView.as_view(), name='schema'),  # Swagger schema view
    path('swagger/schema.json', SpectacularJSONAPIView.as_view(), name='schema-json'),
    path('swagger/schema.yaml', SpectacularYAMLAPIView.as_view(), name='schema-yaml'),
    path('swagger/', SpectacularRedocView.as_view(url_name='schema'), name='swagger-ui'),  # Swagger UI view
    path('admin/', admin.site.urls),
]


if settings.DEBUG:
    import debug_toolbar
    urlpatterns += [
        path('__debug__/', include(debug_toolbar.urls)),
    ]

from myapp import urls as myapp_urls

urlpatterns += [
    path('api/', include(myapp_urls)),
]