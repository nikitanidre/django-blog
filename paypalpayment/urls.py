from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('paypal.urls')),
    path('empapp/', include('empapp.urls')),
    path('media/', include('mediaapp.urls')),
]
