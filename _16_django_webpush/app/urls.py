
from django.urls import path
from django.views.generic import TemplateView

from . import views

app_name = 'app'

urlpatterns = [
    path('', views.index, name='index'),
    path('user_webpush', views.user_webpush, name='user_webpush'),
    path('group_webpush', views.group_webpush, name='group_webpush'),
    path('custom_group_create', views.custom_group_create, name='custom_group_create'),
    path('custom_group_webpush', views.custom_group_webpush, name='custom_group_webpush'),

]
