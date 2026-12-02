from django.db import models
from django.conf import settings
from django.core.validators import MinLengthValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


class Pet(models.Model):
    class Species(models.TextChoices):
        DOG = 'dog', 'Dog'
        CAT = 'cat', 'Cat'
        OTHER = 'other', 'Other'

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='pets'
    )
    name = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(2)]
    )
    species = models.CharField(
        max_length=20,
        choices=Species.choices
    )
    breed = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(name__regex=r'\S'),
                name='pet_name_not_blank'
            ),
        ]

    def clean(self):
        if self.birth_date and self.birth_date > timezone.localdate():
            raise ValidationError({
                'birth_date': 'Birth date cannot be in the future.'
            })

    def __str__(self):
        return f'{self.name} ({self.owner.username})'


class CareRecord(models.Model):
    class RecordType(models.TextChoices):
        VACCINATION = 'vaccination', 'Vaccination'
        MEDICATION = 'medication', 'Medication'

    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='care_records'
    )
    record_type = models.CharField(
        max_length=20,
        choices=RecordType.choices
    )
    title = models.CharField(
        max_length=150,
        validators=[MinLengthValidator(2)]
    )
    date = models.DateField()
    next_due_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(title__regex=r'\S'),
                name='care_record_title_not_blank'
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(next_due_date__isnull=True) |
                    models.Q(next_due_date__gte=models.F('date'))
                ),
                name='care_due_date_not_before_record_date'
            ),
        ]

    def clean(self):
        if self.next_due_date and self.date and self.next_due_date < self.date:
            raise ValidationError({
                'next_due_date': 'Next due date cannot be before the record date.'
            })

    def __str__(self):
        return f'{self.title} - {self.pet.name}'