from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import group_required
from .forms import CategoryForm
from .models import Category

STAFF = ("Librarian", "Administrator")


@group_required(*STAFF)
def category_list(request):
    categories = Category.objects.all()
    return render(request, "books/category_list.html", {"categories": categories})


@group_required(*STAFF)
def category_create(request):
    form = CategoryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Category created.")
        return redirect("category_list")
    return render(request, "books/category_form.html", {"form": form, "title": "Add category"})


@group_required(*STAFF)
def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Category updated.")
        return redirect("category_list")
    return render(request, "books/category_form.html", {"form": form, "title": "Edit category"})


@group_required(*STAFF)
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        category.delete()
        messages.success(request, "Category deleted.")
        return redirect("category_list")
    return render(request, "books/category_confirm_delete.html", {"category": category})