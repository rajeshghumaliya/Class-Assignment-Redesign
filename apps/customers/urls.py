from django.urls import path

from .views import (
    CustomerLoginPlaceholderView,
    CustomerRegisterPlaceholderView,
    CustomersIndexView,
)

app_name = 'customers'

urlpatterns = [
    path('', CustomersIndexView.as_view(), name='index'),
    path('register/', CustomerRegisterPlaceholderView.as_view(), name='register'),
    path('login/', CustomerLoginPlaceholderView.as_view(), name='login'),
]
