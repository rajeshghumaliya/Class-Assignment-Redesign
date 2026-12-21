from django.apps import apps as django_apps
from django.conf import settings
from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse


class ProjectConfigurationTests(TestCase):
    """Verify core Week 1 project configuration, apps, static/media, and homepage."""

    def test_required_apps_registered(self):
        expected_labels = [
            'rest_framework',
            'content',
            'customers',
            'orders',
            'dashboard',
            'payments',
            'enquiries',
        ]
        for label in expected_labels:
            self.assertTrue(
                django_apps.is_installed(
                    'rest_framework' if label == 'rest_framework' else f'apps.{label}'
                ),
                f'App {label} is not installed',
            )

    def test_static_and_media_configuration(self):
        self.assertEqual(settings.STATIC_URL, '/static/')
        self.assertEqual(settings.MEDIA_URL, '/media/')
        self.assertTrue(settings.MEDIA_ROOT.name == 'media')
        self.assertIsNotNone(finders.find('css/main.css'))
        self.assertIsNotNone(finders.find('js/main.js'))
        self.assertIsNotNone(finders.find('images/hero-illustration.svg'))

    def test_homepage_renders_successfully(self):
        url = reverse('content:home')
        self.assertEqual(url, '/')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'base.html')
        self.assertTemplateUsed(response, 'content/home.html')
        self.assertContains(response, 'Class Assignment Help')
        self.assertContains(response, 'Core Support Services')
        self.assertContains(response, 'css/main.css')
        self.assertContains(response, 'js/main.js')
