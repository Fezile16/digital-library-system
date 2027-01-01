from django.contrib import messages
from django.contrib.auth.models import Group
from django.shortcuts import render, redirect

from .decorators import group_required
from .forms import RegisterForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            member_group = Group.objects.get(name="Member")
            user.groups.add(member_group)
            messages.success(request, "Account created. You can now log in.")
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})


@group_required("Librarian", "Administrator")
def staff_area(request):
    return render(request, "accounts/staff_area.html")