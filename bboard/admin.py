from django.contrib import admin

from bboard.models import Bb, Rubric, IceCream, Location


class BbAdmin(admin.ModelAdmin):
    list_display = ('title_and_price', 'content', 'price', 'published', 'rubric')
    list_display_links = ('title_and_price', 'content')
    search_fields = ('title_and_price', 'content')

admin.site.register(Bb, BbAdmin)
admin.site.register(Rubric)
admin.site.register(IceCream)
admin.site.register(Location)
