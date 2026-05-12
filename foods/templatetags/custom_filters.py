from django import template

register = template.Library()

@register.filter
def split(value, separator):
    """Split a string by a separator"""
    return value.split(separator)
