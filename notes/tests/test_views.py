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
        self.user = User.objects.create_user(username='omid', password='1234')
        self.client.force_login(self.user)
        
        note_category = Category.objects.create(name='private', user=self.user)
        self.note = Note.note_manager.create(
            owner=self.user,
            title='new note',
            body='this is a sample note',
            category=note_category,
        )

        self.url = reverse(
            'notes:note_delete',
            kwargs={'slug': self.note.slug}
        )

    def test_behavior_of_get_method(self):
        response = self.client.get(self.url)
        
        existing_note = Note.note_manager.active().for_user(self.user)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'notes/note_confirm_delete.html')

        self.assertQuerySetEqual(
            existing_note,
            ['new note'],
            transform=lambda note: note.title
            )

    def test_behavior_of_post_method(self):
        response = self.client.post(self.url)

        self.assertRedirects(
            response,
            reverse('notes:note_list'),
            status_code=302,
        )

        self.assertFalse(Note.note_manager.filter(pk=self.note.pk).exists())