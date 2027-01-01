from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import group_required
from .forms import BookForm, CategoryForm
from .models import Book, Category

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

@group_required(*STAFF)
def book_list(request):
    books = Book.objects.select_related("category")
    return render(request, "books/book_list.html", {"books": books})


@group_required(*STAFF)
def book_create(request):
    form = BookForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Book added.")
        return redirect("book_list")
    return render(request, "books/book_form.html", {"form": form, "title": "Add book"})


@group_required(*STAFF)
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, instance=book)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Book updated.")
        return redirect("book_list")
    return render(request, "books/book_form.html", {"form": form, "title": "Edit book"})


@group_required(*STAFF)
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        messages.success(request, "Book deleted.")
        return redirect("book_list")
    return render(request, "books/book_confirm_delete.html", {"book": book})