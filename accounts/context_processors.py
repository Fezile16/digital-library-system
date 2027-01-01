def roles(request):
    user = request.user
    is_staff_role = user.is_authenticated and (
        user.is_superuser
        or user.groups.filter(name__in=["Librarian", "Administrator"]).exists()
    )
    return {"is_librarian": is_staff_role}