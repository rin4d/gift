from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.conf import settings
from .forms import ProfileForm
from .models import Profile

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
def my_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("my_profile")
    else:
        form = ProfileForm(instance=profile)
    return render(request, "accounts/profile.html", {"form": form, "profile": profile})
