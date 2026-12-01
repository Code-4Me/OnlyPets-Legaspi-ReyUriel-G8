
from django.db import models
from django.conf import settings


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
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=20, choices=Species.choices)
    breed = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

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
    title = models.CharField(max_length=150)
    date = models.DateField()
    next_due_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.title} - {self.pet.name}'
