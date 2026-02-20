from django.contrib import auth
from django.shortcuts import render, redirect


def logout(request):
    auth.logout(request) # django auth앱 logout호출
    return redirect('index')