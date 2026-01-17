from django.shortcuts import render, redirect, get_object_or_404 
from django.contrib import messages
from django.contrib.auth.decorators import login_required 

from .models import Activity, Registration
from .forms import ActivityForm, RegisterParticipantForm
from django.http import JsonResponse
from django.db.models import Count


def activity_list(request):
    activities = Activity.objects.all().order_by("date")
    return render(request, "activities/activity_list.html", {
        "activities": activities
    })


def create_activity(request):
    if request.method == "POST":
        form = ActivityForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Activity created!")
            return redirect("activity_list")
    else:
        form = ActivityForm()

    return render(request, "activities/create_activity.html", {"form": form})


def activity_calendar(request):
    return render(request, "activities/calendar.html")


def activities_json(request):
    activities = Activity.objects.annotate(num_regs=Count("registrations"))

    events = []
    for a in activities:
        events.append({
            "title": a.title,
            "start": a.date.isoformat(),
            "url": f"/activities/",  # you can change this later to a detail page
            "extendedProps": {
                "capacity": a.capacity,
                "registered": a.num_regs,
            }
        })
    return JsonResponse(events, safe=False)


@login_required
def register_activity(request, activity_id):
    activity = get_object_or_404(Activity, id=activity_id)

    # caregiver-only in this version
    if not hasattr(request.user, "profile") or request.user.profile.role != "caregiver":
        messages.error(request, "Only caregivers can register individuals.")
        return redirect("activity_list")

    if request.method == "POST":
        form = RegisterParticipantForm(request.POST, caregiver_user=request.user)
        if form.is_valid():
            participant = form.cleaned_data["participant"]

            # capacity check
            if activity.registrations.count() >= activity.capacity:
                messages.error(request, "This activity is full.")
                return redirect("activity_list")

            # duplicate check
            if Registration.objects.filter(activity=activity, participant=participant).exists():
                messages.warning(request, f"{participant.name} is already registered.")
                return redirect("activity_list")

            Registration.objects.create(
                activity=activity,
                participant=participant,
                created_by=request.user
            )
            messages.success(request, f"Registered {participant.name} for {activity.title}!")
            return redirect("activity_list")
    else:
        form = RegisterParticipantForm(caregiver_user=request.user)

    return render(request, "activities/register_participant.html", {
        "activity": activity,
        "form": form
    })
