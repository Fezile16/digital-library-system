from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("staff/", views.staff_area, name="staff_area"),
    path("members/", views.member_list, name="member_list"),
    path("members/<int:pk>/edit/", views.member_edit, name="member_edit"),
]