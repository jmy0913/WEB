from django.urls import path
from . import views


# namespace 지정
app_name = 'first'

urlpatterns = [
  path('', views.index, name='index'),
  path('foo/', views.foo, name='foo'),
  path('bar/', views.bar, name='bar'),  
]
