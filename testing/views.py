from django.core.serializers import serialize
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

@api_view(['GET', 'POST'])
def api_tasklist(request):
    if request.method == 'GET':
        tasks = TaskList.objects.all()
        serializer = TaskListSerializer(tasks, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = TaskListSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    return None


@api_view(['GET', 'DELETE', 'PUT', 'PATCH'])
def api_tasklist_detail(request, pk):
    task = TaskList.objects.get(pk=pk)
    if request.method == 'GET':
        serializer = TaskListSerializer(task)
        return Response(serializer.data)
    elif request.method == 'DELETE':
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    elif request.method == 'PUT' or request.method == 'PATCH':
        serializer = TaskListSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


