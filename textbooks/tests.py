from django.test import TestCase
from django.urls import reverse
from .models import Textbook

class TextbookTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        # COMP346
        Textbook.objects.create(
            title="OS Concepts", author="Silberschatz",
            edition=10, condition="like_new",
            course_code="COMP346", available=True
        )
        Textbook.objects.create(
            title="Hidden Book", author="X",
            edition=1, condition="old",
            course_code="COMP346", available=False   # should NOT show
        )

        # COMP352
        Textbook.objects.create(
            title="Algo", author="CLRS",
            edition=3, condition="old",
            course_code="COMP352", available=True
        )
        Textbook.objects.create(
            title="DSA Workbook", author="Ahmed",
            edition=2, condition="good",
            course_code="COMP352", available=True
        )
        Textbook.objects.create(
            title="Outdated DSA", author="Unknown",
            edition=1, condition="old",
            course_code="COMP352", available=False   # should NOT show
        )

        # COMP248
        Textbook.objects.create(
            title="Java Foundations", author="Lewis",
            edition=5, condition="good",
            course_code="COMP248", available=True
        )

        # Mixed casing + spaces (to test save normalization / iexact filtering)
        Textbook.objects.create(
            title="Networks", author="Kurose",
            edition=8, condition="good",
            course_code="  comp346  ", available=True
        )

    def test_model_str(self):
        b = Textbook.objects.get(title="OS Concepts")
        self.assertIn("OS Concepts", str(b))
        self.assertIn("Silberschatz", str(b))
        self.assertIn("COMP346", str(b))

    def test_course_code_is_normalized_on_save(self):
        b = Textbook.objects.get(title="Networks")
        self.assertEqual(b.course_code, "COMP346")  # upper/strip in save()

    def test_filter_by_course_shows_only_available(self):
        # expects your URL pattern name to be 'textbook_list' with <course_code>
        url = reverse('textbook_list', kwargs={'course_code': 'COMP352'})
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)

        books = resp.context['textbooks']
        titles = {b.title for b in books}
        self.assertIn("Algo", titles)
        self.assertIn("DSA Workbook", titles)
        self.assertNotIn("Outdated DSA", titles)  # available=False filtered out

    def test_filter_is_case_insensitive(self):
        url = reverse('textbook_list', kwargs={'course_code': 'comp346'})
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        titles = {b.title for b in resp.context['textbooks']}
        # Should include both “OS Concepts” and “Networks”
        self.assertIn("OS Concepts", titles)
        self.assertIn("Networks", titles)
        self.assertNotIn("Hidden Book", titles)  # not available

    def test_empty_state_message(self):
        url = reverse('textbook_list', kwargs={'course_code': 'COMP999'})
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertQuerysetEqual(resp.context['textbooks'], [])
        self.assertContains(resp, "No textbooks", status_code=200)

    def test_template_shows_required_fields(self):
        url = reverse('textbook_list', kwargs={'course_code': 'COMP346'})
        resp = self.client.get(url)
        self.assertContains(resp, "Available Textbooks")
        self.assertContains(resp, "OS Concepts")
        self.assertContains(resp, "Silberschatz")
        # Edition shown when present
        self.assertContains(resp, "10")
        # Condition label via get_condition_display
        self.assertTrue(
            ("Like New" in resp.content.decode()) or
            ("Good" in resp.content.decode()) or
            ("Old" in resp.content.decode())
        )

class AllTextbooksViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        Textbook.objects.create(
            title="DB Systems", author="Ramakrishnan",
            edition=3, condition="good",
            course_code="COMP353", available=True
        )
        Textbook.objects.create(
            title="ML Intro", author="Bishop",
            edition=2, condition="like_new",
            course_code="COMP472", available=True
        )
        Textbook.objects.create(
            title="Hidden ML", author="X",
            edition=1, condition="old",
            course_code="COMP472", available=False
        )

    def test_all_books_view_lists_only_available(self):
        # Only if you added the “all books” route at /textbooks/
        url = reverse('textbook_list_all')  # adjust if you used a different name
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        titles = {b.title for b in resp.context['textbooks']}
        self.assertIn("DB Systems", titles)
        self.assertIn("ML Intro", titles)
        self.assertNotIn("Hidden ML", titles)

