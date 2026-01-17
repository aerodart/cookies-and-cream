from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CaregiverSignupForm(UserCreationForm):
    # one name per line, easy UX
    participant_names = forms.CharField(
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "rows": 4,
            "placeholder": "Enter individual names, one per line.\nE.g.\nAlicia Tan\nBen Tan"
        }),
        help_text="One name per line."
    )

    class Meta:
        model = User
        fields = ["username", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # add bootstrap classes
        self.fields["username"].widget.attrs.update({"class": "form-control"})
        self.fields["password1"].widget.attrs.update({"class": "form-control"})
        self.fields["password2"].widget.attrs.update({"class": "form-control"})
