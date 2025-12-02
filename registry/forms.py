from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ["code", "age", "sex", "notes"]
        labels = {
            "code": "Код пацієнта",
            "age": "Вік",
            "sex": "Стать",
            "notes": "Примітки",
        }
