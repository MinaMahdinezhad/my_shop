from django import template
from ..models import Product, Comment
from django.db.models import Count

register = template.Library()

@register.simple_tag()
def total_products():
    return Product.objects.count()


@register.simple_tag()
def total_comments():
    return Comment.objects.all().count()

@register.simple_tag()
def most_popular_products(count=5):
    return Product.objects.all().annotate(comments_count=Count('comments')).order_by('-comments_count')[:count]

@register.inclusion_tag("partials/latest_products.html")
def latest_products(count=4):
    l_products=Product.objects.order_by('-updated')[:count]
    context = {
        'l_products' : l_products
    }
    return context