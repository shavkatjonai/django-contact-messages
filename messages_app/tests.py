from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage


class ContactMessageTests(TestCase):
    def test_home_page_shows_form(self):
        response = self.client.get(reverse("contact_form"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Xabar yuborish")

    def test_valid_message_is_saved_and_redirected(self):
        response = self.client.post(
            reverse("contact_form"),
            {
                "first_name": "Furqat",
                "last_name": "Yo‘ldoshev",
                "phone": "+998993554555",
                "email": "abcd@gmail.com",
                "message": "Assalomu alaykum",
            },
        )
        self.assertRedirects(response, reverse("xabarlar"))
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_messages_page_shows_saved_message(self):
        ContactMessage.objects.create(
            first_name="Aziz",
            last_name="Topilov",
            phone="+998995478787",
            email="aziz.topilov@mail.ru",
            message="Django darslari haqida xabar",
        )
        response = self.client.get(reverse("xabarlar"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Aziz")
        self.assertContains(response, "Django darslari haqida xabar")

    def test_invalid_email_does_not_save(self):
        response = self.client.post(
            reverse("contact_form"),
            {
                "first_name": "Javohir",
                "last_name": "O‘ktamov",
                "phone": "+998945455565",
                "email": "xato-email",
                "message": "Salom",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)
