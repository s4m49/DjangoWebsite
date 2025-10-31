from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers
from rest_framework_nested import routers;DefaultRouter

router = routers.DefaultRouter()
router.register("carts", views.CartViewSet)
router.register('Items', views.ItemViewSet)

CartRouter = routers.NestedDefaultRouter(router, 'carts', lookup='cart')
CartRouter.register('items', views.CartItemViewSet, basename='cart-items')
# creating routes for the cart items withing the cart url
item_router = routers.NestedDefaultRouter(router, 'Items', lookup='Item')
item_router.register('Details', views.DetailsViewSet, basename='Items-details')


urlpatterns = [
    path('', include(item_router.urls)),
    path('', include(router.urls)),
    path('', include(CartRouter.urls))
]
