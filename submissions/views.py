from django.shortcuts import redirect, render

from .forms import RegistrationForm
from .models import Registration


def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("success")
    else:
        form = RegistrationForm()

    return render(request, "submissions/register.html", {"form": form})


def success_view(request):
    return render(request, "submissions/success.html")


def list_view(request):
    registrations = Registration.objects.order_by("-created_at")
    return render(request, "submissions/list.html", {"registrations": registrations})

