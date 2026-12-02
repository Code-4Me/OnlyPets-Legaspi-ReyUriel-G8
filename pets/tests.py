from datetime import date

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .models import Pet, CareRecord

User = get_user_model()


class PetCareTests(TestCase):

    def setUp(self):
        self.owner = User.objects.create_user(
            username='testowner',
            password='TestPass123!',
            full_name='Test Owner',
            email='owner@test.com',
            role='pet_owner'
        )

        self.other_owner = User.objects.create_user(
            username='otherowner',
            password='TestPass123!',
            full_name='Other Owner',
            email='other@test.com',
            role='pet_owner'
        )

        self.admin = User.objects.create_user(
            username='testadmin',
            password='TestPass123!',
            full_name='Test Admin',
            email='admin@test.com',
            role='admin'
        )

        self.pet = Pet.objects.create(
            owner=self.owner,
            name='Buddy',
            species='dog',
            breed='Labrador'
        )

    def test_pet_list_requires_login(self):
        response = self.client.get(reverse('pet_list'))
        self.assertEqual(response.status_code, 302)

    def test_pet_owner_can_view_own_pet_list(self):
        self.client.login(username='testowner', password='TestPass123!')
        response = self.client.get(reverse('pet_list'))
        self.assertEqual(response.status_code, 200)

    def test_pet_creation_with_valid_input(self):
        self.client.login(username='testowner', password='TestPass123!')

        response = self.client.post(reverse('pet_create'), {
            'name': 'Max',
            'species': 'dog',
            'breed': 'Beagle',
        })

        self.assertEqual(response.status_code, 302)
        self.assertTrue(Pet.objects.filter(name='Max', owner=self.owner).exists())

    def test_pet_creation_with_invalid_input(self):
        self.client.login(username='testowner', password='TestPass123!')

        response = self.client.post(reverse('pet_create'), {
            'name': '',
            'species': 'invalid',
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Pet.objects.filter(owner=self.owner, name='').exists())

    def test_user_cannot_access_another_owners_pet(self):
        self.client.login(username='otherowner', password='TestPass123!')

        response = self.client.get(
            reverse('pet_update', kwargs={'pk': self.pet.pk})
        )

        self.assertEqual(response.status_code, 404)

    def test_admin_cannot_access_pet_management(self):
        self.client.login(username='testadmin', password='TestPass123!')

        response = self.client.get(reverse('pet_list'))

        self.assertEqual(response.status_code, 403)

    def test_care_record_creation_with_valid_input(self):
        self.client.login(username='testowner', password='TestPass123!')

        response = self.client.post(
            reverse('care_record_create', kwargs={'pet_id': self.pet.pk}),
            {
                'record_type': 'vaccination',
                'title': 'Rabies Vaccine',
                'date': '2026-12-01',
                'next_due_date': '2027-12-01',
                'notes': 'First dose',
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            CareRecord.objects.filter(pet=self.pet, title='Rabies Vaccine').exists()
        )

    def test_care_record_rejects_invalid_due_date(self):
        self.client.login(username='testowner', password='TestPass123!')

        response = self.client.post(
            reverse('care_record_create', kwargs={'pet_id': self.pet.pk}),
            {
                'record_type': 'vaccination',
                'title': 'Invalid Vaccine',
                'date': '2026-12-10',
                'next_due_date': '2026-12-01',
                'notes': '',
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            CareRecord.objects.filter(pet=self.pet, title='Invalid Vaccine').exists()
        )

    def test_user_cannot_access_another_owners_care_records(self):
        self.client.login(username='otherowner', password='TestPass123!')

        response = self.client.get(
            reverse('care_record_list', kwargs={'pet_id': self.pet.pk})
        )

        self.assertEqual(response.status_code, 404)

    def test_pet_delete_get_does_not_delete_pet(self):
        self.client.login(username='testowner', password='TestPass123!')

        response = self.client.get(
            reverse('pet_delete', kwargs={'pk': self.pet.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Pet.objects.filter(pk=self.pet.pk).exists())

    def test_pet_update_with_valid_input(self):
        self.client.login(username='testowner', password='TestPass123!')

        response = self.client.post(
            reverse('pet_update', kwargs={'pk': self.pet.pk}),
            {
                'name': 'Buddy Updated',
                'species': 'dog',
                'breed': 'Golden Retriever',
                'birth_date': '',
            }
        )

        self.assertEqual(response.status_code, 302)
        self.pet.refresh_from_db()
        self.assertEqual(self.pet.name, 'Buddy Updated')

    def test_pet_creation_rejects_future_birth_date(self):
        self.client.login(username='testowner', password='TestPass123!')

        response = self.client.post(reverse('pet_create'), {
            'name': 'Future Pet',
            'species': 'dog',
            'breed': 'Beagle',
            'birth_date': '2099-01-01',
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            Pet.objects.filter(name='Future Pet', owner=self.owner).exists()
        )

    def test_pet_delete_with_post(self):
        self.client.login(username='testowner', password='TestPass123!')

        response = self.client.post(
            reverse('pet_delete', kwargs={'pk': self.pet.pk})
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(Pet.objects.filter(pk=self.pet.pk).exists())

    def test_care_record_delete_get_does_not_delete_record(self):
        self.client.login(username='testowner', password='TestPass123!')

        record = CareRecord.objects.create(
            pet=self.pet,
            record_type='vaccination',
            title='Rabies Vaccine',
            date=date(2026, 12, 1),
        )

        response = self.client.get(
            reverse(
                'care_record_delete',
                kwargs={'pet_id': self.pet.pk, 'pk': record.pk}
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(CareRecord.objects.filter(pk=record.pk).exists())