from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['full_name', 'phone', 'group', 'birth_date', 'passport_id', 'gender', 'status', 'image']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'search-input', 'placeholder': 'F.I.SH'}),
            'phone': forms.TextInput(attrs={'class': 'search-input', 'placeholder': 'Telefon'}),
            'group': forms.Select(attrs={'class': 'search-input'}),
            'birth_date': forms.DateInput(attrs={'class': 'search-input', 'type': 'date'}),
            'passport_id': forms.TextInput(attrs={'class': 'search-input', 'placeholder': 'Passport ID'}),
            'gender': forms.Select(attrs={'class': 'search-input'}),
            'status': forms.Select(attrs={'class': 'search-input'}),
            'image': forms.FileInput(attrs={'class': 'search-input'}),
        }