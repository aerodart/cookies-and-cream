from django.urls import path
from .views import (
    activity_list, create_activity,
    activity_calendar, activities_json,
    register_activity
)

urlpatterns = [
    path('', activity_list, name='activity_list'),
    path('create/', create_activity, name='create_activity'),
    path('calendar/', activity_calendar, name='activity_calendar'),
    path('events.json', activities_json, name='activities_json'),
    path('register/<int:activity_id>/', register_activity, name='register_activity'),
]
