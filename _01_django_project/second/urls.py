from django.urls import path
from . import views

# namespace 지정
app_name = 'second'

urlpatterns = [
  path('', views.index, name='index'),
  path('hello/', views.hello, name='hello'), 
]
