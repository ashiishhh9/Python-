from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def blogposts(request):
    return HttpResponse("All blogs posts")

