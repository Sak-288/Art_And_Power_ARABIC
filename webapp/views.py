from django.http import HttpResponse
from django.shortcuts import render, redirect
from types import SimpleNamespace
from django.conf import settings


def home(request):
    return render(request, "webapp/home.html")

def contact(request):
    return render(request, "webapp/contact.html")