from django import forms
from .models import StudentAttendance

class StudentForm(forms.ModelForm):
    class Meta:
        model = StudentAttendance
        fields = '__all__'
