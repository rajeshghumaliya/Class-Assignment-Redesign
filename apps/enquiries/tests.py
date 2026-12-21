from django.test import TestCase
from django.urls import reverse


class EnquiriesAppTests(TestCase):
    """Verify URL routing and template rendering for the enquiries app."""

    def test_enquiries_index_view(self):
        url = reverse('enquiries:index')
        self.assertEqual(url, '/enquiries/')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'base.html')
        self.assertTemplateUsed(response, 'enquiries/index.html')
