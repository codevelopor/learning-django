from django.shortcuts import render
from django.http import HttpResponse
from . import models


# project1

# Create your views here.
def home(request):
    return HttpResponse("Hii, Welcome to the Homepage")

def projects(request):

    return HttpResponse('Here are my projects')