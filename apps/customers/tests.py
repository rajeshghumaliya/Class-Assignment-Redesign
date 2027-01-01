from django.test import TestCase
from django.urls import reverse


class CustomersAppTests(TestCase):
    """Verify URL routing and template rendering for the customers app."""

    def test_customers_index_view(self):
        url = reverse('customers:index')
        self.assertEqual(url, '/customers/')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'base.html')
        self.assertTemplateUsed(response, 'customers/index.html')

    def test_customer_register_placeholder_view(self):
        url = reverse('customers:register')
        self.assertEqual(url, '/customers/register/')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'base.html')
        self.assertTemplateUsed(response, 'customers/register.html')
        self.assertContains(response, 'Customer Registration')

    def test_customer_login_placeholder_view(self):
        url = reverse('customers:login')
        self.assertEqual(url, '/customers/login/')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'base.html')
        self.assertTemplateUsed(response, 'customers/login.html')
        self.assertContains(response, 'Customer Login')
