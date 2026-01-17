from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.contrib.auth.models import User
from accounts.models import Participant

class Activity(models.Model):
    title = models.CharField(max_length=100)
    date = models.DateField()
    capacity = models.IntegerField(validators =[MinValueValidator(1)])

    def __str__(self):
        return self.title

class Registration(models.Model):
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, related_name= 'registrations')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} → {self.activity.title}"

class Registration(models.Model):
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, related_name="registrations")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['activity', 'user'], name='unique_activity_user')
        ]

    def __str__(self):
        return f"{self.user.username} → {self.activity.title}"
    