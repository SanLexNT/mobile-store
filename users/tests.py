from http import HTTPStatus

from django.test import TestCase
from django.urls import reverse

from users.models import User


class UserRegistrationViewTestCase(TestCase):
    fixtures = ['socialapp.json']

    def setUp(self):
        self.path = reverse('users:registration')

    def test_user_registration_get(self):
        response = self.client.get(self.path)

        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(response.context_data['title'], 'Регистрация')
        self.assertTemplateUsed(response, 'users/registration.html')

    def test_user_registration_post(self):
        data = {
            'first_name': 'Aleksey', 'last_name': 'Batsulya',
            'username': 'sanlex', 'email': 'thesanlex@mail.com',
            'password1': '12345678pR', 'password2': '12345678pR'
        }
        response = self.client.post(self.path, data)
        username = data['username']

        self.assertEqual(response.status_code, HTTPStatus.FOUND)
        self.assertRedirects(response, reverse('users:login'))
        self.assertTrue(User.objects.filter(username=username).exists())
