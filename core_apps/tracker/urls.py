from django.contrib import admin
from django.urls import path, include
from core_apps.tracker import views

urlpatterns = [
    path("", views.HomeView.as_view(), name="tracker_home")
]