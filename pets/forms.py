
from django import forms
from .models import Pet, CareRecord


class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = ['name', 'species', 'breed', 'birth_date']
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }


class CareRecordForm(forms.ModelForm):
    class Meta:
        model = CareRecord
        fields = ['record_type', 'title', 'date', 'next_due_date', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'next_due_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        date = cleaned_data.get('date')
        next_due_date = cleaned_data.get('next_due_date')

        if date and next_due_date and next_due_date < date:
            self.add_error(
                'next_due_date',
                'Next due date cannot be before the record date.'
            )

        return cleaned_data
