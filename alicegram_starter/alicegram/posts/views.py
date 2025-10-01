from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.conf import settings
from .models import Post
from .forms import PostForm, CommentForm

def couple_only(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            from django.contrib.auth.views import redirect_to_login
            return redirect_to_login(request.get_full_path())
        if request.user.username not in settings.ALLOWED_USERNAMES:
            from django.http import HttpResponseForbidden
            return HttpResponseForbidden("accès privé : réservé à vous deux ❤️")
        return view_func(request, *args, **kwargs)
    return wrapper

@login_required
@couple_only
def feed(request):
    posts = Post.objects.select_related("author").prefetch_related("comments__author")
    post_form = PostForm()
    comment_form = CommentForm()
    return render(request, "posts/feed.html", {
        "posts": posts,
        "post_form": post_form,
        "comment_form": comment_form,
    })

@login_required
@couple_only
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "posté ✨")
        else:
            messages.error(request, "oups, vérifie le formulaire")
    return redirect("feed")

@login_required
@couple_only
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request, "commentaire ajouté 💬")
        else:
            messages.error(request, "oups, ton commentaire est vide ?")
    return redirect("feed")

@login_required
@couple_only
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    if request.method == "POST":
        post.delete()
        messages.success(request, "post supprimé 🗑️")
        return redirect("feed")
    return redirect("feed")
