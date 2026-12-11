from django.test import TestCase, Client
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Student, AcademyDetails, Coach

class AcademyTests(TestCase):
    def setUp(self):
        self.admin = get_user_model().objects.create_superuser('testadmin', password='Test-only-long-password!')
        self.student = Student.objects.create(name='Sample Student', gender='Other', age=18, style='Jazz', date='2026-01-01', state='Sample', email='student@example.com')

    def test_public_pages(self):
        for page in ['home','about','contact','register']:
            response = self.client.get(reverse(page))
            self.assertEqual(response.status_code, 200)
            self.assertNotContains(response, 'Manage students')
            self.assertNotContains(response, 'Sample Student')

    def test_admin_routes_protected(self):
        for page, args in [('dashboard', []), ('students_list', []), ('pricing', []), ('manage_contact', []), ('manage_coaches', []), ('add_coach', []), ('password_change', []), ('edit_student', [self.student.pk]), ('delete_student', [self.student.pk])]:
            self.assertRedirects(self.client.get(reverse(page, args=args)), reverse('admin_login'))
        self.client.post(reverse('delete_student', args=[self.student.pk]))
        self.assertTrue(Student.objects.filter(pk=self.student.pk).exists())
        ordinary = get_user_model().objects.create_user('ordinary', password='Test-only-long-password!')
        self.client.force_login(ordinary)
        self.assertRedirects(self.client.get(reverse('dashboard')), reverse('admin_login'))

    def test_admin_changes_public_content(self):
        self.client.force_login(self.admin)
        self.client.post(reverse('pricing'), {'pricing': 'New offer'})
        self.assertContains(self.client.get(reverse('about')), 'New offer')
        self.client.post(reverse('manage_contact'), {'address':'Updated address','email':'academy@example.com','phone':'123456789'})
        self.assertContains(self.client.get(reverse('contact')), 'Updated address')
        self.client.post(reverse('add_coach'), {'name':'New Coach','email':'coach@example.com','phone':'123456789'})
        self.assertContains(self.client.get(reverse('contact')), 'New Coach')

    def test_delete_requires_post_and_csrf(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.admin)
        url = reverse('delete_student', args=[self.student.pk])
        self.assertEqual(client.get(url).status_code, 200)
        self.assertTrue(Student.objects.filter(pk=self.student.pk).exists())
        self.assertEqual(client.post(url).status_code, 403)
        self.client.force_login(self.admin)
        self.client.post(url)
        self.assertFalse(Student.objects.filter(pk=self.student.pk).exists())

    def test_registration(self):
        response = self.client.post(reverse('register'), {'name':'New Student','gender':'Female','age':19,'style':'Ballet','date':'2026-01-01','state':'Sample','email':'new@example.com'})
        self.assertRedirects(response, reverse('thank_you'))
        self.assertTrue(Student.objects.filter(name='New Student').exists())

    def test_login_and_password_change(self):
        self.assertRedirects(self.client.post(reverse('admin_login'), {'username':'testadmin','password':'Test-only-long-password!'}), reverse('dashboard'))
        self.assertRedirects(self.client.post(reverse('password_change'), {'old_password':'Test-only-long-password!','new_password1':'Changed-test-password-42!','new_password2':'Changed-test-password-42!'}), reverse('dashboard'))
        self.admin.refresh_from_db()
        self.assertTrue(self.admin.check_password('Changed-test-password-42!'))
