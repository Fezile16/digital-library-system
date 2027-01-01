from django.contrib import messages
from django.contrib.auth.models import Group, User
from django.shortcuts import get_object_or_404, redirect, render

from .decorators import group_required
from .forms import MemberForm, RegisterForm
from .models import Member

STAFF = ("Librarian", "Administrator")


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


@group_required(*STAFF)
def staff_area(request):
    return render(request, "accounts/staff_area.html")


@group_required(*STAFF)
def member_list(request):
    # Accounts created before 5.6 have no record yet, so create them here
    for user in User.objects.filter(groups__name="Member"):
        Member.objects.get_or_create(user=user)
    members = (
        Member.objects.filter(user__groups__name="Member")
        .select_related("user")
        .order_by("user__username")
    )
    return render(request, "accounts/member_list.html", {"members": members})


@group_required(*STAFF)
def member_edit(request, pk):
    member = get_object_or_404(Member, pk=pk)
    form = MemberForm(request.POST or None, instance=member)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Member record updated.")
        return redirect("member_list")
    return render(
        request,
        "accounts/member_form.html",
        {"form": form, "member": member},
    )