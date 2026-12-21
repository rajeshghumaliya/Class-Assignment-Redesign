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
