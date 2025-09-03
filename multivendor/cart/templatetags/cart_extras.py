from django import template
from products.models import Product

register = template.Library()

@register.filter
def get_item(products_dict, key):
    return Product.objects.get(pk=key)

@register.filter
def mul(value, arg):
    return value * arg
