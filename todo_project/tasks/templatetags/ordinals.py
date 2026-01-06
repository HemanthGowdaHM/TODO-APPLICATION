from django import template

register = template.Library()

@register.filter
def ordinal(value):
    try:
        n = int(value)
    except (TypeError, ValueError):
        return value

    # Handle 11-13 as special case
    if 10 <= (n % 100) <= 20:
        suffix = 'th'
    else:
        suffix = {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')

    return f"{n}{suffix}"