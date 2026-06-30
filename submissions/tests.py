from django.test import TestCase
from django.urls import reverse

from .forms import RegistrationForm
from .models import Registration


class RegistrationModelTests(TestCase):
    def test_str_contains_name_and_email(self):
        r = Registration.objects.create(
            full_name="Alice Doe",
            email="alice@example.com",
            phone="+1 555 123 4567",
            address="123 Main St",
        )
        s = str(r)
        self.assertIn("Alice Doe", s)
        self.assertIn("alice@example.com", s)


class RegistrationFormTests(TestCase):
    def test_valid_form(self):
        form = RegistrationForm(
            data={
                "full_name": "Alice Doe",
                "email": "alice@example.com",
                "phone": "+1 555 123 4567",
                "address": "123 Main St",
            }
        )
        self.assertTrue(form.is_valid(), msg=form.errors.as_json())

    def test_missing_required_fields_invalid(self):
        form = RegistrationForm(data={})
        self.assertFalse(form.is_valid())

    def test_phone_validation_rejects_bad_input(self):
        form = RegistrationForm(
            data={
                "full_name": "Alice Doe",
                "email": "alice@example.com",
                "phone": "abc",
                "address": "123 Main St",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("phone", form.errors)

    def test_duplicate_email_rejected(self):
        Registration.objects.create(
            full_name="Existing",
            email="dup@example.com",
            phone="+1 555 123 4567",
            address="123 Main St",
        )

        form = RegistrationForm(
            data={
                "full_name": "New",
                "email": "dup@example.com",
                "phone": "+1 555 999 0000",
                "address": "456 Other St",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)


class RegistrationViewTests(TestCase):
    def test_register_get_renders_form(self):
        resp = self.client.get(reverse("register"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Registration Form")

    def test_register_post_valid_redirects_to_success(self):
        resp = self.client.post(
            reverse("register"),
            data={
                "full_name": "Alice Doe",
                "email": "alice2@example.com",
                "phone": "+1 555 123 4567",
                "address": "123 Main St",
            },
        )
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp["Location"], reverse("success"))
        self.assertEqual(Registration.objects.count(), 1)

    def test_register_post_invalid_shows_errors(self):
        resp = self.client.post(
            reverse("register"),
            data={
                "full_name": "Alice Doe",
                "email": "not-an-email",
                "phone": "abc",
                "address": "123 Main St",
            },
        )
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "error")

