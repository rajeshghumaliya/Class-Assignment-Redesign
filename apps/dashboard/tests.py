from django.test import TestCase
from django.urls import reverse


class DashboardAppTests(TestCase):
    """Verify URL routing and template rendering for the dashboard app."""

    def test_dashboard_index_view(self):
        url = reverse('dashboard:index')
        self.assertEqual(url, '/dashboard/')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'base.html')
        self.assertTemplateUsed(response, 'dashboard/index.html')
