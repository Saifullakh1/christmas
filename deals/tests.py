import re

from django.conf import settings
from django.contrib.auth import SESSION_KEY, get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from .models import Notification


class FormCsrfRecoveryTests(TestCase):
    password = 'Holiday-wishes_83!'

    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.previous_sender = users.create_user('previous-sender', 'previous@example.test')
        cls.sender = users.create_user('sender', 'sender@example.test', password=cls.password)
        cls.recipient = users.create_user('recipient', 'recipient@example.test')

    def setUp(self):
        self.client = Client(enforce_csrf_checks=True)

    def recovery_link(self, response):
        self.assertEqual(response.status_code, 403)
        link = re.search(r'<a\b[^>]*\bhref="([^"]+)"[^>]*>\s*Open a fresh form\s*</a>', response.text)
        self.assertIsNotNone(link)
        return link.group(1)

    def test_stale_greeting_is_rejected_after_account_switch_and_fresh_form_works(self):
        self.client.force_login(self.previous_sender)
        home_url = reverse('index')
        greeting_action = reverse('send_greeting')
        self.assertContains(self.client.get(home_url), f'action="{greeting_action}"')
        stale_token = self.client.cookies[settings.CSRF_COOKIE_NAME].value

        login_response = self.client.post(reverse('login'), {
            'username': self.sender.username,
            'password': self.password,
            'csrfmiddlewaretoken': stale_token,
        })
        self.assertRedirects(login_response, home_url, fetch_redirect_response=False)
        self.assertNotEqual(self.client.cookies[settings.CSRF_COOKIE_NAME].value, stale_token)

        failure = self.client.post(greeting_action, {
            'email': self.recipient.email,
            'csrfmiddlewaretoken': stale_token,
        })
        retry_url = self.recovery_link(failure)
        self.assertEqual(retry_url, f'{home_url}#greetings')
        self.assertFalse(Notification.objects.exists())

        self.assertContains(self.client.get(retry_url), f'action="{greeting_action}"')
        new_token = self.client.cookies[settings.CSRF_COOKIE_NAME].value
        delivery = self.client.post(greeting_action, {
            'email': self.recipient.email,
            'csrfmiddlewaretoken': new_token,
        })
        self.assertRedirects(delivery, retry_url, fetch_redirect_response=False)
        notification = Notification.objects.get()
        self.assertEqual(notification.sender, self.sender)
        self.assertEqual(notification.recipient, self.recipient)

    def test_rejected_login_recovery_ignores_posted_redirect(self):
        login_url = reverse('login')
        self.client.get(login_url)

        failure = self.client.post(login_url, {
            'username': self.sender.username,
            'password': self.password,
            'next': 'https://example.test/',
        })

        self.assertEqual(self.recovery_link(failure), login_url)
        self.assertNotIn(SESSION_KEY, self.client.session)
