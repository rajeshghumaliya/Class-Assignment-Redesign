from django.urls import path

from .views import (
    AboutPlaceholderView,
    HomeView,
    PricingPlaceholderView,
    ServicesPlaceholderView,
)

app_name = 'content'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('services/', ServicesPlaceholderView.as_view(), name='services'),
    path('pricing/', PricingPlaceholderView.as_view(), name='pricing'),
    path('about/', AboutPlaceholderView.as_view(), name='about'),
]
