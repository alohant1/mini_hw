from django.contrib import admin
from django.db.models import F

from bboard.models import Bb, Rubric
from testapp.models import Machine


class PriceListFilter(admin.SimpleListFilter):
    title = 'По цене'
    parameter_name = 'price'

    def lookups(self, request, model_admin):
        return (
            ('low', 'Низкая'),
            ('medium', 'Средняя'),
            ('high on crack', 'Высокая'),
        )

    def queryset(self, request, queryset):
        if self.value() == 'low':
            return queryset.filter(price__lt=500)
        elif self.value() == 'medium':
            return queryset.filter(price__gte=500, price__lt=5000)
        elif self.value() == 'high on crack':
            return queryset.filter(price__gte=5000)

@admin.action(description='Уменьшить цену вдвое')
def discount_50(modeladmin, request, queryset):
    f = F('price')
    for rec in queryset:
        rec.price = f / 2
        rec.save()
    modeladmin.message_user(request, 'Действие выполнено')


@admin.register(Bb)
class BbAdmin(admin.ModelAdmin):
    list_display = ('title_and_price', 'content', 'price', 'published', 'rubric')
    list_display_links = ('title', 'content')

    list_editable = ('price', 'rubric')
    ordering = ['-price']

    search_fields = ('title', 'content')
    search_help_text = 'Поиск по названию и содержимому'

    actions = (discount_50,)

    # list_filter = (PriceListFilter,)
    #
    # fields = (('title', 'price'), 'content')
    # readonly_fields = ('published',)
    # radio_fields = {'rubric': admin.VERTICAL}

    def get_list_display(self, request):
        ld = ['title', 'content', 'price']
        if request.user.is_superuser:
            ld += ['published', 'rubric']
        return ld


    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(is_hidden=False)

    @admin.display(description='Название и рубрика')
    def title_and_rubric(self, rec):
        return f'{rec.title} ({rec.rubric.name})'

    # title_and_rubric.short_description = 'Название и рубрика'

# @admin.register(Bb, Rubric, Machine)
# class UniversalPicturesAdmin(admin.ModelAdmin):
#     pass

class BbInLine(admin.StackedInline):
    model = Bb
    extra = 1
    # can_delete = False



@admin.register(Rubric)
class RubricAdmin(admin.ModelAdmin):
    inlines = [BbInLine]


# admin.site.register(Bb, BbAdmin)
# admin.site.register(Rubric)


