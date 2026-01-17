from django import forms
from .models import Activity
from accounts.models import Participant

class ActivityForm(forms.ModelForm):
    class Meta:
        model = Activity
        fields = ['title', 'date', 'capacity']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Art Therapy'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'capacity': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
        }

class RegisterParticipantForm(forms.Form):
    participant = forms.ModelChoiceField(
        queryset=Participant.objects.none(),
        widget=forms.Select(attrs={"class": "form-select"})
    )

    def __init__(self, *args, caregiver_user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if caregiver_user is not None:
            self.fields["participant"].queryset = Participant.objects.filter(caregiver=caregiver_user)