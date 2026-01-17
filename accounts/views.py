from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib.auth.forms import AuthenticationForm


from .forms import CaregiverSignupForm
from .models import Profile, Participant

def home(request):
    return render(request, "accounts/home.html")

def caregiver_signup(request):
    if request.method == "POST":
        form = CaregiverSignupForm(request.POST)
        if form.is_valid():
            user = form.save()  # creates user + hashes password

            # create profile as caregiver
            Profile.objects.create(user=user, role="caregiver")

            # create participants
            raw = form.cleaned_data["participant_names"]
            names = [line.strip() for line in raw.splitlines() if line.strip()]
            for name in names:
                Participant.objects.create(caregiver=user, name=name)

            login(request, user)  # log in immediately after signup
            return redirect("activity_list")
    else:
        form = CaregiverSignupForm()

    return render(request, "accounts/signup.html", {"form": form})


class StyledAuthForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update({"class": "form-control"})
        self.fields["password"].widget.attrs.update({"class": "form-control"})


class CaregiverLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = StyledAuthForm
    redirect_authenticated_user = True
    success_url = reverse_lazy("activity_list")

class CaregiverLogoutView(LogoutView):
    next_page = reverse_lazy("home")

# Create your views here.
