from django.urls import path
from . import views

urlpatterns = [
    path('media_list/', views.media_list, name='media_list'),
]
