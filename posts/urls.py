from django.urls import path
from . import views

urlpatterns = [
    path('post/<slug:slug>/', views.post, name='post-detail'),
    path('post/<slug:slug>/like/', views.like_post, name='like-post'),
]