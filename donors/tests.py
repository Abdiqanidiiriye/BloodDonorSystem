from django.test import TestCase
from django.urls import reverse

from .forms import DonorForm
from .models import BloodDonor


def make_donor(**kwargs):
    data = {
        'name': 'Ahmed Hassan',
        'blood_group': 'O+',
        'phone': '+252 61 234 5678',
        'email': 'ahmed@example.com',
        'city': 'Hargeisa',
        'available': True,
    }
    data.update(kwargs)
    return BloodDonor.objects.create(**data)


class DonorModelTests(TestCase):

    def test_str_returns_name(self):
        donor = make_donor()
        self.assertEqual(str(donor), 'Ahmed Hassan')

    def test_new_donor_is_available_by_default(self):
        donor = BloodDonor.objects.create(
            name='Fatima Ali', blood_group='A+', phone='0612345678', city='Burao'
        )
        self.assertTrue(donor.available)


class DonorFormValidationTests(TestCase):

    def valid_data(self, **overrides):
        data = {
            'name': 'Ahmed Hassan',
            'blood_group': 'O+',
            'phone': '+252 61 234 5678',
            'email': '',
            'city': 'Hargeisa',
            'available': True,
        }
        data.update(overrides)
        return data

    def test_valid_data_passes(self):
        self.assertTrue(DonorForm(data=self.valid_data()).is_valid())

    def test_name_too_short_is_rejected(self):
        form = DonorForm(data=self.valid_data(name='Al'))
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)

    def test_name_with_digits_is_rejected(self):
        form = DonorForm(data=self.valid_data(name='Ahmed123'))
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)

    def test_phone_with_letters_is_rejected(self):
        form = DonorForm(data=self.valid_data(phone='06ABC45678'))
        self.assertFalse(form.is_valid())
        self.assertIn('phone', form.errors)

    def test_phone_too_short_is_rejected(self):
        form = DonorForm(data=self.valid_data(phone='123'))
        self.assertFalse(form.is_valid())
        self.assertIn('phone', form.errors)

    def test_invalid_email_is_rejected(self):
        form = DonorForm(data=self.valid_data(email='not-an-email'))
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)


class DonorCrudViewTests(TestCase):

    def setUp(self):
        self.donor = make_donor()

    def test_list_page_loads(self):
        response = self.client.get(reverse('donor_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ahmed Hassan')

    def test_create_donor(self):
        response = self.client.post(reverse('register_donor'), {
            'name': 'Fatima Ali',
            'blood_group': 'A+',
            'phone': '0612345678',
            'email': '',
            'city': 'Burao',
            'available': 'on',
        })
        self.assertRedirects(response, reverse('donor_list'))
        self.assertTrue(BloodDonor.objects.filter(name='Fatima Ali').exists())

    def test_create_with_invalid_data_shows_errors(self):
        response = self.client.post(reverse('register_donor'), {
            'name': 'X', 'blood_group': 'A+', 'phone': '0612345678', 'city': 'Burao',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(BloodDonor.objects.filter(name='X').exists())

    def test_update_donor(self):
        response = self.client.post(reverse('update_donor', args=[self.donor.id]), {
            'name': 'Ahmed Hassan Ali',
            'blood_group': 'B+',
            'phone': '+252 61 234 5678',
            'email': 'ahmed@example.com',
            'city': 'Berbera',
            'available': 'on',
        })
        self.assertRedirects(response, reverse('donor_list'))
        self.donor.refresh_from_db()
        self.assertEqual(self.donor.name, 'Ahmed Hassan Ali')
        self.assertEqual(self.donor.blood_group, 'B+')
        self.assertEqual(self.donor.city, 'Berbera')

    def test_update_page_loads_with_existing_values(self):
        response = self.client.get(reverse('update_donor', args=[self.donor.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'value="Ahmed Hassan"')

    def test_delete_requires_post(self):
        response = self.client.get(reverse('delete_donor', args=[self.donor.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(BloodDonor.objects.filter(id=self.donor.id).exists())

    def test_delete_donor(self):
        response = self.client.post(reverse('delete_donor', args=[self.donor.id]))
        self.assertRedirects(response, reverse('donor_list'))
        self.assertFalse(BloodDonor.objects.filter(id=self.donor.id).exists())

    def test_toggle_availability(self):
        self.client.post(reverse('toggle_availability', args=[self.donor.id]))
        self.donor.refresh_from_db()
        self.assertFalse(self.donor.available)

    def test_missing_donor_returns_404(self):
        response = self.client.get(reverse('update_donor', args=[9999]))
        self.assertEqual(response.status_code, 404)


class DonorSearchTests(TestCase):

    def setUp(self):
        make_donor(name='Ahmed Hassan', blood_group='O+', city='Hargeisa')
        make_donor(name='Fatima Ali', blood_group='A+', city='Burao', phone='0612345678')
        make_donor(name='Omar Yusuf', blood_group='O+', city='Berbera', phone='0623456789')

    def test_search_by_blood_group(self):
        response = self.client.get(reverse('donor_list'), {'blood_group': 'A+'})
        self.assertContains(response, 'Fatima Ali')
        self.assertNotContains(response, 'Ahmed Hassan')

    def test_search_by_city_is_case_insensitive(self):
        response = self.client.get(reverse('donor_list'), {'city': 'hargeisa'})
        self.assertContains(response, 'Ahmed Hassan')
        self.assertNotContains(response, 'Fatima Ali')

    def test_search_by_name(self):
        response = self.client.get(reverse('donor_list'), {'name': 'omar'})
        self.assertContains(response, 'Omar Yusuf')
        self.assertNotContains(response, 'Fatima Ali')

    def test_combined_search(self):
        response = self.client.get(reverse('donor_list'), {'blood_group': 'O+', 'city': 'Berbera'})
        self.assertContains(response, 'Omar Yusuf')
        self.assertNotContains(response, 'Ahmed Hassan')
