# Import the path
from django.urls import path
from . import views


urlpatterns = [
    path('allposts', views.blogposts)
]