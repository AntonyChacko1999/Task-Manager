from django import forms
from api.models import Task


class Taskform(forms.ModelForm):

    class Meta:

        model = Task

        fields = ["title", "description", "assigned_to", "status", "due_date"]

        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "assigned_to": forms.Select(attrs={"class": "form-control"}),
            "status": forms.Select(attrs={"class": "form-control"}),
            "due_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }
