from django.urls import path
from . import views

urlpatterns = [
    path("categories/", views.category_list, name="category_list"),
    path("categories/add/", views.category_create, name="category_create"),
    path("categories/<int:pk>/edit/", views.category_edit, name="category_edit"),
    path("categories/<int:pk>/delete/", views.category_delete, name="category_delete"),
    path("manage/", views.book_list, name="book_list"),
    path("manage/add/", views.book_create, name="book_create"),
    path("manage/<int:pk>/edit/", views.book_edit, name="book_edit"),
    path("manage/<int:pk>/delete/", views.book_delete, name="book_delete"),
]