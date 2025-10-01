from django import forms
from .models import Post, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["caption", "image", "video"]

    def clean(self):
        cleaned = super().clean()
        img = cleaned.get("image")
        vid = cleaned.get("video")
        if not img and not vid:
            raise forms.ValidationError("mets au moins une image ou une vidéo ❤️")
        return cleaned

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["text"]
        widgets = {
            "text": forms.Textarea(attrs={"rows": 2, "placeholder": "écrire un commentaire…"})
        }
