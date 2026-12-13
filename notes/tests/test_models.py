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

    def test_trashed_notes(self):
        User = get_user_model()

        self.user1 = User.objects.create_user(username='u1',password='1234')
        self.user2 = User.objects.create_user(username='u2', password='12345')

        Note.note_manager.bulk_create(
            [
                Note(
                    owner=self.user1,
                    title='active note user1',
                    body='active note contents'
                ),
                Note(
                    owner=self.user1,
                    title='trashed note user1',
                    body='trashed note contents',
                    deleted_at=timezone.now()
                ),
                Note(
                    owner=self.user2,
                    title='active note user2',
                    body='active note contents'
                ),
                Note(
                    owner=self.user2,
                    title='trashed note user2',
                    body='trashed note contents',
                    deleted_at=timezone.now()
                )
            ]
        )

        query1 = Note.note_manager.for_user(self.user1).trashed()
        query2 = Note.note_manager.for_user(self.user2).trashed()