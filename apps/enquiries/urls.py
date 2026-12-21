from django.urls import path

from .views import EnquiriesIndexView

app_name = 'enquiries'

urlpatterns = [
    path('', EnquiriesIndexView.as_view(), name='index'),
]
