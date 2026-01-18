from django.urls import path
from . import views

urlpatterns = [
    path('', views.subscription_page, name='subscriptions'),
    path('payment/<int:amount>/', views.payment_page, name='payment'),
    path('success/', views.payment_success, name='payment_success'),
]
