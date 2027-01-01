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
        self.assertIsNotNone(finders.find('images/logo.svg'))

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


class Week2PublicLayoutAndPagesTests(TestCase):
    """Verify Week 2 common layout includes, homepage sections, and placeholder pages."""

    def test_homepage_contains_all_eight_sections_and_layout(self):
        response = self.client.get(reverse('content:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'includes/header.html')
        self.assertTemplateUsed(response, 'includes/navbar.html')
        self.assertTemplateUsed(response, 'includes/footer.html')

        expected_phrases = [
            'Explore Services',
            'Get Started',
            'What Class Assignment Help Offers',
            'Our Services',
            'Why Choose Us',
            'How It Works',
            'Choose Your Required Service',
            'Submit Your Assignment Requirements',
            'Track Your Request',
            'Flexible Academic Support Pricing',
            'Frequently Asked Questions',
            'Contact Us',
            'images/logo.svg',
            'images/hero-illustration.svg',
        ]
        for phrase in expected_phrases:
            self.assertContains(response, phrase)

    def test_navigation_and_cta_urls_resolve_without_errors(self):
        route_expectations = [
            ('content:home', '/'),
            ('content:services', '/services/'),
            ('content:pricing', '/pricing/'),
            ('content:about', '/about/'),
            ('enquiries:index', '/enquiries/'),
            ('customers:register', '/customers/register/'),
            ('customers:login', '/customers/login/'),
            ('orders:index', '/orders/'),
        ]
        for route_name, expected_path in route_expectations:
            url = reverse(route_name)
            self.assertEqual(url, expected_path)
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)
            self.assertTemplateUsed(response, 'base.html')
            self.assertTemplateUsed(response, 'includes/header.html')
            self.assertTemplateUsed(response, 'includes/navbar.html')
            self.assertTemplateUsed(response, 'includes/footer.html')
