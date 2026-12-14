from django.test import TestCase
from django.contrib.auth import get_user_model
from django.utils import timezone

from notes.models import Note, Category

class NoteTests(TestCase):
    def test_trashed_notes(self):
        User = get_user_model()

        user1 = User.objects.create_user(username='u1',password='1234')
        user2 = User.objects.create_user(username='u2', password='12345')

        category = Category.objects.create(name='general', user=user1)
        category2 = Category.objects.create(name='work', user=user2)

        Note.note_manager.create(
            owner=user1,
            title='active note user1',
            body='active note contents',
            category=category,
        )
        Note.note_manager.create(
            owner=user1,
            title='trashed note user1',
            body='trashed note contents',
            category=category,
            deleted_at=timezone.now()
        )
        Note.note_manager.create(
            owner=user2,
            title='active note user2',
            body='active note contents',
            category=category2,
        )
        Note.note_manager.create(
            owner=user2,
            title='trashed note user2',
            body='trashed note contents',
            category=category2,
            deleted_at=timezone.now()
        )

        query1 = Note.note_manager.for_user(user1).trashed()
        query2 = Note.note_manager.for_user(user2).trashed()

        self.assertQuerySetEqual(
            query1,
            ['trashed note user1'],
            transform=lambda note: note.title
        )

        self.assertQuerySetEqual(
            query2,
            ['trashed note user2'],
            transform=lambda note: note.title
        )

    def test_active_notes(self):
        User = get_user_model()

        user1 = User.objects.create_user(username='u1',password='1234')
        user2 = User.objects.create_user(username='u2', password='12345')

        category = Category.objects.create(name='general', user=user1)
        category2 = Category.objects.create(name='work', user=user2)

        Note.note_manager.create(
            owner=user1,
            title='active note user1',
            body='active note contents',
            category=category,
        )
        Note.note_manager.create(
            owner=user1,
            title='trashed note user1',
            body='trashed note contents',
            category=category,
            deleted_at=timezone.now()
        )
        Note.note_manager.create(
            owner=user2,
            title='active note user2',
            body='active note contents',
            category=category2,
        )
        Note.note_manager.create(
            owner=user2,
            title='trashed note user2',
            body='trashed note contents',
            category=category2,
            deleted_at=timezone.now()
        )

        query1 = Note.note_manager.for_user(user1).active()
        query2 = Note.note_manager.for_user(user2).active()

        self.assertQuerySetEqual(
            query1,
            ['active note user1'],
            transform=lambda note: note.title
        )

        self.assertQuerySetEqual(
            query2,
            ['active note user2'],
            transform=lambda note: note.title
        )

    def test_change_queryset_chaining_order(self):
        User = get_user_model()
        
        user = User.objects.create_user(username='u1',password='1234')
        category = Category.objects.create(name='general', user=user)

        Note.note_manager.create(
            owner=user,
            title='trashed note',
            body='trashed note contents',
            category=category,
            deleted_at=timezone.now()
        )

        first_for_user = Note.note_manager.for_user(user).trashed()
        first_trashed = Note.note_manager.trashed().for_user(user)

        self.assertQuerySetEqual(first_for_user, first_trashed)