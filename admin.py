from django.contrib import admin
from user.models import Product,Inventory,Signup,Order
admin.site.register(Signup)
admin.site.register(Product)
admin.site.register(Inventory)
admin.site.register(Order)

