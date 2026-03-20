from django.contrib import admin

from testapp.models import Spare, Machine, Note, Img, Whatever


@admin.register(Whatever)
class WhateverAdmin(admin.ModelAdmin):
    list_display = ('name', 'number', 'machine', 'unfunny_words')
    search_fields = ('name', 'number')
    list_editable = ('number', 'unfunny_words')
    list_display_links = ('name', 'machine')

    def get_list_display(self, request):
        ld = ['name', 'number', 'machine', 'unfunny_words']
        if request.user.is_superuser:
            ld += ['funny_words',]
        return ld

admin.site.register(Spare)
admin.site.register(Machine)
admin.site.register(Note)
admin.site.register(Img)
