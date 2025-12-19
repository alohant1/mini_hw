"""
URL configuration for samplesite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path, re_path
from django.views.generic import CreateView

from bboard.models import Bb
from bboard.views import (index, by_rubric,
                          BbCreateView, BbRubricBbsView,
                          add_and_save, bb_detail, )

app_name = 'bboard'

urlpatterns = [
    path('add/', BbCreateView.as_view(), name='add'),
    # path('add/', CreateView.as_view(model=Bb,
    #                                 template_name='create.html'), name='add'),

    # path('add/', add_and_save, name='add'),
    # path('add/', add, name='add'),


    # path('<int:rubric_id>/', by_rubric, name='by_rubric'),
    path('<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),

    path('<int:bb_id>/', bb_detail, name='bbb_detail'),
    path('', index, name='index'),
]

# urlpatterns = [
#     re_path(r'^add/$', BbCreateView.as_view(), name='add'),
#     re_path(r'^(?P<rubric_id>[0-9]*)$', by_rubric, name='by_rubric'),
#     re_path(r'^$', index, name='index'),
#
# ]
