from datetime import date

from django import forms
from .models import Pet, CareRecord


class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = ['name', 'species', 'breed', 'birth_date']
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if not name:
            raise forms.ValidationError('Pet name cannot be empty.')

        return name

    def clean_birth_date(self):
        birth_date = self.cleaned_data.get('birth_date')

        if birth_date and birth_date > date.today():
            raise forms.ValidationError('Birth date cannot be in the future.')

        return birth_date


class CareRecordForm(forms.ModelForm):
    class Meta:
        model = CareRecord
        fields = ['record_type', 'title', 'date', 'next_due_date', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'next_due_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_title(self):
        title = self.cleaned_data['title'].strip()

        if not title:
            raise forms.ValidationError('Record title cannot be empty.')

        return title

    def clean(self):
        cleaned_data = super().clean()
        record_date = cleaned_data.get('date')
        next_due_date = cleaned_data.get('next_due_date')

        if record_date and next_due_date and next_due_date < record_date:
            self.add_error(
                'next_due_date',
                'Next due date cannot be before the record date.'
            )

        return cleaned_data