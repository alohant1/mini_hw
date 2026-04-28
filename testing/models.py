from django.db import models

class TaskList(models.Model):
    id = models.CharField(max_length=5, primary_key=True)
    task = models.CharField(max_length=60, verbose_name='Название задачи')
    desc = models.TextField(verbose_name='Описание')
    created = models.DateTimeField(auto_now_add=True, verbose_name='Созданор')

    def __str__(self):
        return self.task

    class Meta:
        verbose_name = 'Задача',
        verbose_name_plural = 'Задачи',
