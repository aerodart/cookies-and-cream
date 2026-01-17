from django.contrib.auth.models import User
from django.db import models

class Profile(models.Model):
    ROLE_CHOICES = [
        ('caregiver', 'Caregiver'),
        ('individual', 'Individual'),
        ('staff', 'Staff'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

class Profile(models.Model):
    ROLE_CHOICES = [
        ('caregiver', 'Caregiver'),
        ('individual', 'Individual'),
        ('staff', 'Staff'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

    # Helpers (nice to have)
    def is_staff(self):
        return self.role == 'staff'

    def is_caregiver(self):
        return self.role == 'caregiver'

    def is_individual(self):
        return self.role == 'individual'
class Profile(models.Model):
    ROLE_CHOICES = [
        ('caregiver', 'Caregiver'),
        ('staff', 'Staff'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class Participant(models.Model):
    caregiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name="participants")
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} (caregiver: {self.caregiver.username})"
