from django.contrib import admin
from django.http import request
from django.urls import path
from expenses import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("about/<str:name>/<int:age>/", views.about_name, name="about_name"),
]
