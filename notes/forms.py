from django import forms
from django.db import IntegrityError, transaction

from .models import Note, Category

class NoteCreateForm(forms.ModelForm):
    existing_category = forms.ModelChoiceField(
        queryset=Category.objects.none(),
        required=False,
        label='Select a category'
    )

    new_category = forms.CharField(
        required=False,
        label='Or create a new category'
    )

    class Meta:
        model = Note
        fields = ['title', 'body']

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        if self.user:
            self.fields['existing_category'].queryset = Category.objects.filter(user=self.user)

        if self.instance.pk:
            self.initial.update({'existing_category': self.instance.category})

    def clean(self):
        super().clean()

        existing = self.cleaned_data.get('existing_category')
        new_category = self.cleaned_data.get('new_category')

        if not existing and not new_category:
            raise forms.ValidationError(
                'Error! You should select a category, or create one!'
            )

        elif existing and new_category:
            self.add_error(
                None,
                'Error! you can only select an existing category or create one. try again.'
                )

        if existing:
            self.cleaned_data['final_category'] = existing
        else:
            self.cleaned_data['final_category'] = new_category

        return self.cleaned_data

    def save(self, commit = True):
        instance = super().save(False)
        cd_category = self.cleaned_data.get('final_category')

        if isinstance(cd_category, Category):
            instance.category = cd_category
        else:
            instance.category = Category(name=cd_category, user=self.user)

        if commit:
            try:
                with transaction.atomic():
                    if instance.category.pk is None:
                        instance.category.save()

                    instance.save()
            except IntegrityError:
                pass
        return instance