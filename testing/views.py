from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.viewsets import ReadOnlyModelViewSet

from testing.models import TaskList
from testing.serializer import TaskListSerializer


def index(request):
    tasks = TaskList.objects.all()
    context = {'tasks': tasks}
    return render(request, 'index.html', context)


class APITaskSet(ReadOnlyModelViewSet):
    queryset = TaskList.objects.all()
    serializer_class = TaskListSerializer

@api_view(['GET'])
def api_tasklist(request):
    if request.method == 'GET':
        rubrics = TaskList.objects.all()
        serializer = TaskListSerializer(rubrics, many=True)
        return Response(serializer.data)

