from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from bboard.views import index
from testapp.views import add_img, add_pdf, fake_index

app_name = 'testapp'

urlpatterns = [

    path('', index, name='index'),
    path('add/', add_img, name='add'),
    path('add_pdf/', add_pdf, name='add_pdf'),
    path('fake_index/', fake_index, name='fake_index'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
