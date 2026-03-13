
from django.contrib import admin
from django.urls import path, include

from bboard.views import index
from testapp.views import add_img, test_email

app_name = 'testapp'

urlpatterns = [

    path('', index, name='index'),
    path('add/', add_img, name='add'),
    path('test_email/', test_email, name='test_email'),
]