from django.db import models
from django.contrib.auth.models import User

def post_media_image_path(instance, filename):
    return f"posts/{instance.author.username}/images/{filename}"

def post_media_video_path(instance, filename):
    return f"posts/{instance.author.username}/videos/{filename}"

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    caption = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to=post_media_image_path, blank=True, null=True)
    video = models.FileField(upload_to=post_media_video_path, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"post de {self.author} ({self.created_at:%Y-%m-%d %H:%M})"

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(max_length=600)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"comment by {self.author}"
