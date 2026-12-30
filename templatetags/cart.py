# from django import template

# register = template.Library()

# @register.filter(name='is_in_cart')
# def is_in_cart(product,cart):
#     if not cart:
#         return False
   
#     for id in cart.keys():
#         if int(id)==product.id:
#             return True
#     return False;

    
    

# @register.filter(name='cart_quantity')
# def cart_quantity(product,cart):
#     keys=cart.keys()
#     for id in keys:
#         if int(id) == product.id:
#             return cart.get(id)
#     return 0;
from django import template

register = template.Library()

@register.filter
def is_in_cart(product, cart):
    if not cart:
        return False
    return str(product.id) in cart

@register.filter
def cart_quantity(product, cart):
    if not cart:
        return 0
    return cart.get(str(product.id), 0)

@register.simple_tag
def cart_total_count(cart):
    if not cart:
        return 0
    return sum(cart.values())