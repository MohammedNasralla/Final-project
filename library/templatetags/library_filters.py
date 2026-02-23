from django import template
from django.utils import timezone

register = template.Library()


@register.filter
def star_rating(value):
    """Convert a numeric rating to star icons HTML."""
    try:
        rating = float(value)
    except (ValueError, TypeError):
        return ''
    full_stars = int(rating)
    half_star = 1 if rating - full_stars >= 0.5 else 0
    empty_stars = 5 - full_stars - half_star
    html = '<span class="star-rating">'
    html += '<i class="bi bi-star-fill text-warning"></i>' * full_stars
    if half_star:
        html += '<i class="bi bi-star-half text-warning"></i>'
    html += '<i class="bi bi-star text-warning"></i>' * empty_stars
    html += '</span>'
    return html


@register.filter
def is_overdue(due_date):
    """Check if a date is overdue."""
    if due_date and timezone.now() > due_date:
        return True
    return False


@register.filter
def days_until(due_date):
    """Get days until due date."""
    if due_date:
        delta = due_date - timezone.now()
        return max(delta.days, 0)
    return 0


@register.filter
def multiply(value, arg):
    """Multiply value by arg."""
    try:
        return int(value) * int(arg)
    except (ValueError, TypeError):
        return 0


@register.filter
def range_filter(value):
    """Create a range for iteration."""
    try:
        return range(int(value))
    except (ValueError, TypeError):
        return range(0)


@register.filter
def subtract(value, arg):
    """Subtract arg from value."""
    try:
        return int(value) - int(arg)
    except (ValueError, TypeError):
        return 0
