

from django.urls import path, re_path
from django.views.generic import CreateView

from bboard.models import Bb
from bboard.views import (index, BbDetailView,
                          BbCreateView, BbRubricBbsView, BbUpdateView,
                          BbDeleteView, CreateRub, rubrics, bbs, )

app_name = 'bboard'




urlpatterns = [
    path('add/', BbCreateView.as_view(), name='add'),
    path('rubrics/', rubrics, name='rubrics'),
    path('bbs/<int:rubric_id>', bbs, name='bbs'),


    path('create/', CreateRub.as_view(), name='create_rubric'),
    path('update/<int:pk>', BbUpdateView.as_view(), name='update'),
    path('delete/<int:pk>', BbDeleteView.as_view(), name='delete'),

    path('<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),
    path('detail/<int:pk>/', BbDetailView.as_view(), name='detail'),
    path('', index, name='index'),
]
