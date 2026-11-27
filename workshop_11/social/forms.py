from django import forms
from social.models import Post, Comment

class PostCreationForm(forms.ModelForm):
    class Meta:
        model = Post
        exclude = ["author"]

class CommentCreationForm(forms.ModelForm):
    class Meta:
        model = Comment
        exclude = ["author", "post"]

    