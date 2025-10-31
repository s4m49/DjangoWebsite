from django.urls import path
from . import views

urlpatterns = [
    path('', views.Items , name='home' ),

    path('create-item/', views.createItem , name='create-item'),

    path('update-project/<str:pk>/', views.updateItem, name='update-item'),

    path('delete-project/<str:pk>/', views.deleteItem, name='delete-item'),

    path('Cart/', views.Cart, name='cart'),

    path('delete-cart/', views.deleteCart, name='delete-cart'),

    path('checkout/', views.Checkout, name='Checkout'),

    path('transaction/', views.Transactions, name='transaction'),

    path('transaction-page/<str:pk>/', views.TransactionPage, name='transaction-page')

]
