from django.urls import path
from .views import home, caregiver_signup, CaregiverLoginView, CaregiverLogoutView

urlpatterns = [
    path('', home, name="home"),
    path('signup/', caregiver_signup, name="caregiver_signup"),
    path('login/', CaregiverLoginView.as_view(), name="login"),
    path('logout/', CaregiverLogoutView.as_view(), name="logout"),
]
