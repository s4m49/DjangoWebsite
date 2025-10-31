from django.http import JsonResponse
from rest_framework.viewsets import ModelViewSet, GenericViewSet
from rest_framework.mixins import CreateModelMixin, RetrieveModelMixin, DestroyModelMixin
from .serializers import CartSerializer, CartItemSerializer, AddCartItemSerializer, ItemSerializer, ItemDetailsSerializer,UpdateCartItemSerializer
from ItemManagement.models import Cart, CartItem, Item, ItemDetails

class ItemViewSet(ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer


class CartViewSet(CreateModelMixin, RetrieveModelMixin, GenericViewSet):
    queryset= Cart.objects.all()
    serializer_class = CartSerializer

class CartItemViewSet(ModelViewSet):

    http_method_names = ['get', 'post', 'patch', 'delete'] 
    # only these methods can be used on a cart item
    def get_queryset(self):
        return CartItem.objects.filter(Cart_id = self.kwargs['cart_pk'])
    serializer_class = CartItemSerializer

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return AddCartItemSerializer
        elif self.request.method == 'PATCH':
            return UpdateCartItemSerializer
        return CartItemSerializer
    # changing the class based on the http method.

    def get_serializer_context(self):
        return {'Cart_id': self.kwargs['cart_pk']}
    

    
class DetailsViewSet(ModelViewSet):
    serializer_class = ItemDetailsSerializer

    def get_queryset(self):
        return ItemDetails.objects.filter(Items_id = self.kwargs['Item_pk'])

    def get_serializer_context(self):
        return {'Items_id': self.kwargs['Item_pk']}

