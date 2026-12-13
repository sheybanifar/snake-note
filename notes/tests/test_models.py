from django.test import TestCase
from django.contrib.auth import get_user_model
from django.utils import timezone

from notes.models import Note, Category

class NoteTests(TestCase):
    # def setUp(self):
    #     User = get_user_model()

    #     self.user = User.objects.create_user(username='peach', password='1234')
        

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

        active_note = Note.note_manager.for_user(self.user).active().get()
        trashed_note = Note.note_manager.for_user(self.user).trashed().get()

        self.assertEqual('first note', active_note.title)
        self.assertEqual('second note', trashed_note.title)

    def test_get_trashed_notes(self):
        User = get_user_model()

        self.user1 = User.objects.create_user(username='u1',password='1234')
        self.user2 = User.objects.create_user(username='u2', password='12345')

        note1 = Note.note_manager.create(
            owner=user,
            title='active note',
            body='active note contents'
        )
        note2 = Note.objects.create(
            title='trashed note',
            body='trashed note contents',
            deleted_at=timezone.now()
        )