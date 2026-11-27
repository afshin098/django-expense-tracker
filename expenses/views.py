from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    return HttpResponse("Welcome to Expenses Tracker!")


def about(request):
    name = request.GET.get("name")
    return HttpResponse(f"hello {name}, Welcome to About page")


def about_name(request, name, age):
    return HttpResponse(f"hello {name}, Welcome to About page - Your Age is:{age}")
