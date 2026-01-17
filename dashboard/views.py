from django.shortcuts import render
from django.db.models import Count
from accounts.utils import staff_required
from activities.models import Activity, Registration
from django.http import HttpResponse
import csv

@staff_required
def dashboard_home(request):
    activities = Activity.objects.annotate(num_regs=Count("registrations")).order_by("date")

    selected_activity_id = request.GET.get("activity")
    registrations = None
    selected_activity = None

    if selected_activity_id:
        selected_activity = Activity.objects.get(id=selected_activity_id)
        registrations = (
            Registration.objects
            .filter(activity_id=selected_activity_id)
            .select_related("user")   # because your Registration has user
            .order_by("-registered_at")
        )

    return render(request, "dashboard/dashboard_home.html", {
        "activities": activities,
        "selected_activity": selected_activity,
        "registrations": registrations,
    })

@staff_required
def export_registrations_csv(request, activity_id):
    activity = Activity.objects.get(id=activity_id)

    regs = (
        Registration.objects
        .filter(activity=activity)
        .select_related("user")   # IMPORTANT: matches your model
        .order_by("registered_at")
    )

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = (
        f'attachment; filename="registrations_activity_{activity_id}.csv"'
    )

    writer = csv.writer(response)
    writer.writerow(["Activity", "Date", "Username", "Registered At"])

    for r in regs:
        writer.writerow([
            activity.title,
            activity.date,
            r.user.username,
            r.registered_at,
        ])

    return response
