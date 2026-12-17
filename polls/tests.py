from django.test import TestCase


class VistasTests(TestCase):
    def test_inicio(self):
        r = self.client.get('/')
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Hello, Django!')

    def test_encuestas(self):
        r = self.client.get('/polls/')
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'polls index')
