from django import template
from django.utils.safestring import mark_safe

register = template.Library()

@register.filter(name='cur')
# @register.filter(name='cur', expects_localtime=True)
def currency(value, name='тг.'):
    return f'{value:.2f} {name}'

@register.filter(name='halve')
def halve(value):
    half = len(value) // 2
    return f'{value[:half]}'

# register.filter('currency'. currency)

@register.simple_tag
def lst(sep, *args):
    return mark_safe(f'{sep.join(args)} (Итого: <strong>{len(args)})</strong>')

@register.simple_tag
def sepa(sep, *args):
    return sep.join(args)

@register.inclusion_tag('tags/ulist.html')
def ulist(*args):
    return {'items': args}
