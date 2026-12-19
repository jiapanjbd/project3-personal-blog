"""Two separate forms: one for publishing, one for editing."""
from django.forms import ModelForm
from .models import BlogPost


class NewPostForm(ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        labels = {'title': 'Article heading', 'text': 'Full article'}


class EditPostForm(ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        labels = {'title': 'Article heading', 'text': 'Full article'}
