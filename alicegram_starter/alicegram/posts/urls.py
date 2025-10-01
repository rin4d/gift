from django.urls import path
from .views import create_post, add_comment, delete_post

urlpatterns = [
    path('create/', create_post, name='create_post'),
    path('<int:post_id>/comment/', add_comment, name='add_comment'),
    path('<int:post_id>/delete/', delete_post, name='delete_post'),
]
