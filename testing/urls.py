from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.urls import app_name

from testing.views import APITaskSet, index, api_tasklist, api_tasklist_detail

app_name = 'test'

router = DefaultRouter()
router.register('tasklist', APITaskSet)

urlpatterns = [
    path('api/v1/tasklist/<int:pk>/', api_tasklist_detail),
    # path('api/v1/tasklist/', include(router.urls)),
    path('api/v1/tasklist/', api_tasklist),

    path('', index, name='index')
]
