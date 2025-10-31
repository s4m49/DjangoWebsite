from ItemManagement.models import Cart, CartItem, Item, ItemDetails
from rest_framework import serializers
import uuid

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = '__all__'

class LessDetailedItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['Itemid', 'ItemName', 'ItemPrice']
# Gets rid off the fluff so data looks cleaner.
class CartItemSerializer(serializers.ModelSerializer):
    Items = LessDetailedItemSerializer(many=False)
    Sub_Total = serializers.SerializerMethodField(method_name='Sub_total')
    class Meta:
        model = CartItem
        fields = ['id', 'Items', 'quantity', 'Sub_Total']

    def Sub_total(self, cartItem:CartItem):
        return cartItem.quantity * cartItem.Items.ItemPrice 
    # caluclates the item's subtotal
    

class CartSerializer(serializers.ModelSerializer):
    id = serializers.UUIDField(default= uuid.uuid4, read_only=True)
    items = CartItemSerializer(many=True, read_only=True )
    Total_Price = serializers.SerializerMethodField(method_name='main_total')
    class Meta:
        model = Cart
        fields = ["id", "items", 'Total_Price']

    def main_total(self, cart:Cart):
        items = cart.items.all()
        total = sum([item.quantity * item.Items.ItemPrice for item in items])
        return total
    # adding all the items prices. 

class AddCartItemSerializer(serializers.ModelSerializer):
    Items_id = serializers.UUIDField()
    def save(self, **kwargs):
        Cart_id = self.context['Cart_id']
        Items_id = self.validated_data['Items_id']
        quantity = self.validated_data['quantity']

        try:
            cartitem = CartItem.objects.get(Items_id=Items_id, Cart_id=Cart_id)
            cartitem.quantity += quantity
            cartitem.save()
            self.instance = cartitem
        # if item is in cart already, add quantity to existing quantity.
        except:
            self.instance = CartItem.objects.create(Cart_id = Cart_id, **self.validated_data)
            return self.instance
        # if isn't in cart then create new cart item
    class Meta:
        model = CartItem
        fields = ['Items_id', 'Cart_id', 'quantity']


class UpdateCartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ['quantity']
        
class ItemDetailsSerializer(serializers.ModelSerializer):
    class Meta: 
        model = ItemDetails
        fields = ['id', 'created', 'DetailName', 'Description']

    def create(self, validated_data):
        Items_id = self.context['Items_id']
        return ItemDetails.objects.create(Items_id = Items_id, **validated_data)


    