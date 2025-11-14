from django.urls import path
from .views import index, blog_detail, post_like,search

urlpatterns = [
    path('', index, name='index'),
    path('posts/<int:pk>/', blog_detail, name='detail'),
    path('like_posts/<int:pk>/', post_like, name='like'),
    path('post/search_results', search, name='search')
]
