from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Course, CustomUser


@override_settings(STATICFILES_STORAGE="django.contrib.staticfiles.storage.StaticFilesStorage")
class StaffDashboardTests(TestCase):
    def test_staff_without_a_surname_can_open_dashboard(self):
        user = CustomUser.objects.create_user(
            email='staff@example.test', first_name='Example', user_type='2',
        )
        user.staff.course = Course.objects.create(name='Example course')
        user.staff.save()
        self.client.force_login(user)

        response = self.client.get(reverse('staff_home'))

        self.assertContains(response, 'Staff Dashboard')
        self.assertContains(response, 'Total Students')
