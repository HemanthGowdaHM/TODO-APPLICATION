from django import forms
from django.utils import timezone
from .models import Task


class TaskForm(forms.ModelForm):
    due_date = forms.DateTimeField(
        input_formats=['%Y-%m-%dT%H:%M'],
        widget=forms.DateTimeInput(
            attrs={
                'type': 'datetime-local',
                'class': 'form-control',
            }
        ),
    )

    class Meta:
        model = Task
        fields = ['title', 'priority', 'due_date', 'completed']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'completed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_due_date(self):
        due_date = self.cleaned_data.get('due_date')

        if due_date:
            now = timezone.now()

            if due_date <= now:
                raise forms.ValidationError(
                    "Please select a future date and time."
                )

        return due_date