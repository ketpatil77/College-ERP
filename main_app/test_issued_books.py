from datetime import timedelta

from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import Book, CustomUser, IssuedBook


@override_settings(STATICFILES_STORAGE="django.contrib.staticfiles.storage.StaticFilesStorage")
class IssuedBooksViewTests(TestCase):
    def setUp(self):
        staff = CustomUser.objects.create_user(email='staff@example.test', user_type='2')
        self.client.force_login(staff)

    def test_empty_list_renders(self):
        response = self.client.get(reverse('view_issued_book'))

        self.assertContains(response, 'No books have been issued.')

    def test_each_loan_has_its_own_dates_and_fine(self):
        today = timezone.localdate()
        Book.objects.create(name='Example book', author='Example', isbn=123, category='Example')
        due_today = IssuedBook.objects.create(isbn='123', expiry_date=today)
        overdue = IssuedBook.objects.create(isbn='legacy', expiry_date=today - timedelta(days=2))
        IssuedBook.objects.filter(pk=overdue.pk).update(issued_date=today - timedelta(days=20))

        response = self.client.get(reverse('view_issued_book'))

        self.assertContains(response, 'Example book')
        self.assertContains(response, 'Catalog entry unavailable')
        first, second = response.context['details']
        self.assertEqual((first['issued_date'], first['expiry_date'], first['fine']), (
            due_today.issued_date, today, 0,
        ))
        self.assertEqual((second['issued_date'], second['expiry_date'], second['fine']), (
            today - timedelta(days=20), today - timedelta(days=2), 10,
        ))
