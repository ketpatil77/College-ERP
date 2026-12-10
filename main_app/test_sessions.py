from datetime import date

from django.test import SimpleTestCase

from .forms import SessionForm
from .models import Session


class SessionFormTests(SimpleTestCase):
    def test_dates_are_prefilled_in_the_browser_date_input_format(self):
        session = Session(start_year=date(2026, 7, 1), end_year=date(2027, 6, 30))
        form = SessionForm(instance=session)

        self.assertInHTML('<input type="date" name="start_year" value="2026-07-01" class="form-control" required id="id_start_year">', str(form['start_year']))
        self.assertInHTML('<input type="date" name="end_year" value="2027-06-30" class="form-control" required id="id_end_year">', str(form['end_year']))

    def test_reversed_range_marks_the_end_date_invalid(self):
        form = SessionForm({'start_year': '2027-06-30', 'end_year': '2026-07-01'})

        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors['end_year'], ['End date must be on or after the start date.'])

    def test_valid_range_keeps_both_dates(self):
        form = SessionForm({'start_year': '2026-07-01', 'end_year': '2027-06-30'})

        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['end_year'], date(2027, 6, 30))
