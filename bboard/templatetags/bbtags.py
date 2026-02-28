from django import template
from django.utils.safestring import mark_safe

register = template.Library()

@register.filter(name='cur')
# @register.filter(name='cur', expects_localtime=True)
def currency(value, name='тг.'):
    return f'{value:.2f} {name}'


@register.filter(name='announce')
def currency(value, title='Объявление'):
    return mark_safe(f'<strong>{value}</strong> {title}')


@register.filter(name='halved')
def halved(value):
    half = (len(value) // 2)
    return f'{value[:half]} *деление* {value[half:]}'

@register.filter(name='is_a')
def is_a(value):
    if 'a' or 'а' in value:
        return value
    else:
        return 'Фильтр не пройден, данные скрыты'


@register.simple_tag
def lst(sep, *args):
    return mark_safe(f'{sep.join(args)} (Итого: <strong>{len(args)})</strong>')


@register.simple_tag
def line(sep, *args):
    return mark_safe(f'{sep.join(args)} (Итого: <strong>{len(args)})</strong>')


@register.inclusion_tag('tags/ulist.html')
def ulist(*args):
    return {'items': args}


@register.inclusion_tag('tags/hrlist.html')
def hrlist(*args):
    return {'things': args}


