from django.conf import settings
from django.test import TestCase
from django.urls import reverse


class ProjectSetupAndCorePagesTests(TestCase):
    def test_required_apps_registered(self):
        expected_apps = {
            'core',
            'products',
            'services',
            'enquiries',
            'distributors',
            'customers',
            'administration',
        }
        self.assertTrue(expected_apps.issubset(set(settings.INSTALLED_APPS)))

    def test_public_core_pages_render_with_navigation(self):
        pages = [
            ('home', 'core/home.html', 'Albert David Pharmaceutical Information'),
            ('about', 'core/about.html', 'About the Company'),
            ('activities', 'core/activities.html', 'Quality Assurance Audits'),
            ('contact', 'core/contact.html', 'Contact Details'),
        ]
        for url_name, template_name, expected_text in pages:
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, 'base.html')
                self.assertTemplateUsed(response, template_name)
                self.assertContains(response, expected_text)
                self.assertContains(response, reverse('service_list'))
                self.assertContains(response, reverse('contact'))

    def test_unknown_route_returns_404(self):
        response = self.client.get('/non-existent-page/')
        self.assertEqual(response.status_code, 404)
