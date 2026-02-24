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
from bboard.views import (index, BbDetailView,
                          BbCreateView, BbRubricBbsView, BbUpdateView, UserFirstView, UserAllView, search, )

app_name = 'bboard'




urlpatterns = [
    path('add/', BbCreateView.as_view(), name='add'),
    path('update/<int:pk>', BbUpdateView.as_view(), name='update'),

    path('<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),
    path('firstuser/', UserFirstView.as_view(), name='user_view_first'),
    path('alluser/', UserAllView.as_view(), name='user_all_view'),
    path('detail/<int:pk>/', BbDetailView.as_view(), name='detail'),
    path('', index, name='index'),
    path('search/', search, name='search'),
]
