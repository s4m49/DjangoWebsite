from typing import Any
from django.db import models
import uuid
from django.core.validators import MinValueValidator
# Create your models here.
# Item model, holds the information for all the items 
class Item(models.Model):
    ItemName = models.CharField(max_length=200)
    ItemPrice = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)]) # min value validator allows
    # non-integer values to put a limit on, in this case it has to be above 0.
    ItemQuantity = models.PositiveIntegerField(default=0) 
    Itemid = models.UUIDField(default=uuid.uuid4, unique=True, primary_key=True, editable=False) 
    Itemcreated = models.DateTimeField(auto_now_add=True) 
    def __str__(self) -> str:
        return self.ItemName
    
    class Meta:
        ordering = ['ItemQuantity'] # Orders Items by item quantity
    
    
class Cart(models.Model):
    CartId = models.UUIDField(default=uuid.uuid4, primary_key=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return str(self.CartId)

class CartItem(models.Model):
    Cart = models.ForeignKey(Cart, on_delete=models.CASCADE, blank=True, null=True, related_name='items') 
    Items = models.ForeignKey(Item, on_delete=models.CASCADE, blank=True, null=True, related_name='cartitems')
    # Here we need both items and carts as the foreign key as a cartitem needs to be an item and needs to 
    # belong to a cart.
    quantity = models.PositiveSmallIntegerField(default=0) 

class Transaction(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    Transactionid = models.UUIDField(default=uuid.uuid4, unique=True, primary_key=True, editable=False)
    TransactionDescription = models.TextField(max_length=3000, blank=True) 

    def __str__(self) -> str:
        return str(self.Transactionid)
    
class ItemDetails(models.Model):
    Items = models.ForeignKey(Item, on_delete=models.CASCADE, blank=True, related_name='Details+')
    created = models.DateTimeField(auto_now_add=True)
    Description = models.TextField(max_length=3000, blank=True)
    DetailName = models.CharField(max_length=50)

    def __str__(self) -> str:
        return self.DetailName