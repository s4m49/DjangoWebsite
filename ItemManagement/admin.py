from django.contrib import admin

# Register your models here.

from . models import Item, Transaction, Cart, CartItem, ItemDetails

admin.site.register(Item)
admin.site.register(Transaction)
admin.site.register(CartItem)
admin.site.register(Cart)
admin.site.register(ItemDetails)