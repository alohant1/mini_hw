from django.contrib import admin

from bboard.models import Bb, Rubric, Weather


class BbAdmin(admin.ModelAdmin):
    list_display = ('title_and_price', 'content', 'price', 'published', 'rubric')
    list_display_links = ('title_and_price', 'content')
    search_fields = ('title_and_price', 'content')


class WeatherAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'funny_numbers', 'published')
    list_display_links = ('name', 'description')
    search_fields = ('name', 'description')

admin.site.register(Bb, BbAdmin)
admin.site.register(Rubric)
admin.site.register(Weather, WeatherAdmin)
