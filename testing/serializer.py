from rest_framework import serializers
from testing.models import TaskList


class TaskListSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskList

        fields = '__all__'
