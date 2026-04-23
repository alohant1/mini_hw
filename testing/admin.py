from django.contrib import admin

from testing.models import TaskList


class TestAdmin(admin.ModelAdmin):
    list_display = ('task', 'desc', 'created')


admin.site.register(TaskList, TestAdmin)
