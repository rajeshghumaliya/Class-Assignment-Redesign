from django.urls import path

from .views import CustomersIndexView

app_name = 'customers'

urlpatterns = [
    path('', CustomersIndexView.as_view(), name='index'),
]
