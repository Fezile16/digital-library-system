from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("staff/", views.staff_area, name="staff_area"),
]