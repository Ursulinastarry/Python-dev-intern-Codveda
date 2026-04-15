from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import Group
from django.shortcuts import render, redirect
from .forms import RegisterForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            regular_group, created = Group.objects.get_or_create(name="regular_user")
            user.groups.add(regular_group)

            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")


@login_required
def admin_only_page(request):
    if not request.user.is_staff:
        return redirect("dashboard")

    return render(request, "accounts/admin_only.html")
