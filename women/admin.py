from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import TestUserCreationForm, TestUserChangeForm
from .models import *

# class WomenAdmin(admin.ModelAdmin):
#     list_display = ('id', 'title', 'time_create', 'photo', 'is_published')
#     list_display_links = ('id', 'title')
#     search_fields = ('title', 'content')
#     list_editable = ('is_published',)
#     list_filter = ('is_published', 'time_create')
#     prepopulated_fields = {"slug": ("title",)}
#
# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ('id', 'name')
#     list_display_links = ('id', 'name')
#     search_fields = ('name',)
#     prepopulated_fields = {"slug": ("name",)}

class TestUserAdmin(UserAdmin):
    add_form = TestUserCreationForm
    form = TestUserChangeForm
    model = TestUserModel
    list_display = ['email', 'username',]

admin.site.register(TestUserModel, TestUserAdmin)

# admin.site.register(Women, WomenAdmin)
# admin.site.register(Category, CategoryAdmin)
