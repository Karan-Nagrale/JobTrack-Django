from datetime import date, time
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import JobApplication, Interview


class JobTrackTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword123'
        )
        self.other_user = User.objects.create_user(
            username='otheruser',
            password='testpassword123'
        )
        self.application = JobApplication.objects.create(
            user=self.user,
            company_name='TCS',
            job_title='Python Developer',
            job_location='Pune',
            job_type='Full Time',
            applied_date=date(2026, 11, 20),
            status='Applied'
        )
        self.interview = Interview.objects.create(
            job_application=self.application,
            round_name='Technical Round 1',
            interview_date=date(2026, 12, 2),
            interview_time=time(10, 30),
            interview_type='Online'
        )

    def test_login_page_loads(self):
        response = self.client.get(
            reverse('login')
        )
        self.assertEqual(response.status_code, 200)

    def test_dashboard_requires_login(self):
        response = self.client.get(
            reverse('dashboard')
        )
        self.assertEqual(response.status_code, 302)

    def test_dashboard_loads_after_login(self):
        self.client.login(
            username='testuser',
            password='testpassword123'
        )
        response = self.client.get(
            reverse('dashboard')
        )
        self.assertEqual(response.status_code, 200)

    def test_application_list_shows_own_applications(self):
        self.client.login(
            username='testuser',
            password='testpassword123'
        )
        response = self.client.get(
            reverse('application_list')
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'TCS')

    def test_user_cannot_view_other_users_application(self):
        self.client.login(
            username='otheruser',
            password='testpassword123'
        )
        response = self.client.get(
            reverse(
                'application_detail',
                args=[self.application.pk]
            )
        )
        self.assertEqual(response.status_code, 404)

    def test_user_can_view_own_interview(self):
        self.client.login(
            username='testuser',
            password='testpassword123'
        )
        response = self.client.get(
            reverse(
                'interview_detail',
                args=[self.interview.pk]
            )
        )
        self.assertEqual(response.status_code, 200)

    def test_user_cannot_view_other_users_interview(self):
        self.client.login(
            username='otheruser',
            password='testpassword123'
        )
        response = self.client.get(
            reverse(
                'interview_detail',
                args=[self.interview.pk]
            )
        )
        self.assertEqual(response.status_code, 404)

    def test_interview_events_only_show_own_interviews(self):
        self.client.login(
            username='testuser',
            password='testpassword123'
        )
        response = self.client.get(
            reverse('interview_events')
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)
        self.assertIn(
            'TCS',
            response.json()[0]['title']
        )
        
        