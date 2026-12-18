from django.test import TestCase
from django.db import IntegrityError
from django.urls import reverse
from django.contrib.auth import get_user_model

from unittest.mock import patch

from notes.models import Note, Category

class NoteCreateViewTests(TestCase):
    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(
            username='user123',
            password='p@ssw0rd'
        )

        self.client.force_login(self.user)
        self.url = reverse('notes:note_create')

    @patch('notes.models.Note.save', side_effect=IntegrityError)
    def test_note_create_integrity_error(self, mocked_save):
        response = self.client.post(
            self.url,
            data={
                'title': 'Test Note Title',
                'body':  'This is a test for new note.',
                'new_category': 'Society'
            }
        )

        self.assertEqual(response.status_code, 200)
        mocked_save.assert_called_once()

        self.assertFalse(Category.objects.exists())
        self.assertFalse(Note.note_manager.exists())

class NoteDeleteViewTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User(username='omid', password='1234')

        note_category = Category.objects.create(name='private', user=self.user)
        note = Note.note_manager.create(
            owner=self.user,
            title='new note',
            body='this is a sample note',
            category=note_category,
        )

        self.url = reverse(
            'notes:note_delete'
        )

    def test_normal_behavior_of_get_method(self):
        