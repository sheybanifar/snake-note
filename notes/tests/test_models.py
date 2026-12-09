from django.test import TestCase
from django.contrib.auth import get_user_model
from django.utils import timezone

from notes.models import Note, Category

class NoteTests(TestCase):
    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(username='peach', password='1234')
        

    def test_active_and_trashed_notes(self):
        category = Category.objects.create(
            name='category1',
            user=self.user
        )
        note1 = Note.note_manager.create(
                    owner=self.user,
                    title='first note',
                    category=category
                )
        note2 = Note.note_manager.create(
            owner=self.user,
            title='second note',
            category=category,
            deleted_at=timezone.now()
        )

        note1.save()
        note2.save()

        active_note = Note.note_manager.for_user(self.user).active().get()
        trashed_note = Note.note_manager.for_user(self.user).trashed().get()

        self.assertEqual('first note', active_note.title)
        self.assertEqual('second note', trashed_note.title)