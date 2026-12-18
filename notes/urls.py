from django.urls import path

from . import views

app_name = 'notes'

urlpatterns = [
    path('', views.NoteListView.as_view(), name='note_list'),
    path('create/', views.NoteCreateView.as_view(), name='note_create'),
    path('<slug:slug>/', views.NoteDetailView.as_view(), name='note_detail'),
    path('<slug:slug>/edit/', views.NoteUpdateView.as_view(), name='note_update'),
    path('<slug:slug>/delete/', views.NoteDeleteView.as_view(), name='note_delete'),
]