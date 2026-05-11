from django.urls import path
from . import views

urlpatterns = [
    path('blogs', views.blogs),
]

# myproject.co,/app1/blogas