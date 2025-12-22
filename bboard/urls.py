from django.urls import path

from bboard.views import index, other

app_name = 'tsw'

urlpatterns = [
    path('', index, name='index'),
    path('other/', other, name='other'),

]
