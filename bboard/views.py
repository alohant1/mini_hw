from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from django.urls import reverse_lazy
from django.views.generic import CreateView

from bboard.forms import BbForm
from bboard.models import Bb, Rubric


def index(request):
    return render(request, 'index.html')

def other(request):
    return render(request, 'other.html')


