from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("about/<str:name>/<int:age>/", views.about_name, name="about_name"),
    path("profile/<str:name>/<int:age>/", views.profile, name="profile"),
    path("profile/", views.profile_query, name="profile_query"),
    path("expense/calculate/", views.calculate_expense, name="calculate_expense"),
]
