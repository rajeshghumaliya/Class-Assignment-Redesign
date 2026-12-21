from django.test import TestCase
from django.urls import reverse


class OrdersAppTests(TestCase):
    """Verify URL routing and template rendering for the orders app."""

    def test_orders_index_view(self):
        url = reverse('orders:index')
        self.assertEqual(url, '/orders/')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'base.html')
        self.assertTemplateUsed(response, 'orders/index.html')
