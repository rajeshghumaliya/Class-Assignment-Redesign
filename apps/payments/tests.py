from django.test import TestCase
from django.urls import reverse


class PaymentsAppTests(TestCase):
    """Verify URL routing and template rendering for the payments app."""

    def test_payments_index_view(self):
        url = reverse('payments:index')
        self.assertEqual(url, '/payments/')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'base.html')
        self.assertTemplateUsed(response, 'payments/index.html')
