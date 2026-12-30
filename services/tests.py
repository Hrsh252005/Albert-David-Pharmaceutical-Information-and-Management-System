from django.test import TestCase
from django.urls import reverse


class ServicesPagesTests(TestCase):
    def test_service_list_page_renders(self):
        response = self.client.get(reverse('service_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'base.html')
        self.assertTemplateUsed(response, 'services/services_list.html')
        self.assertContains(response, 'Healthcare Services')
        self.assertContains(response, 'Pharmaceutical Manufacturing')
        self.assertContains(response, reverse('contact'))
