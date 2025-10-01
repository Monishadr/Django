from django import template

register = template.Library()

@register.filter(name='split_by')
def split_by(value, delimiter):
    return value.split(delimiter) if value else []
