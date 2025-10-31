from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from . models import Item, Transaction, CartItem
from .forms import ItemForm
from .utils import searchItems, searchTransaction
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
import requests
# Create your views here.
def Items(request):
    Items , ItemSearch = searchItems(request)
    # Here we are importing item search so it filters the results using the search
    # that the user inputting.
    page = request.GET.get('page')
    results = 12
    paginator = Paginator(Items, results)
    try:
        Items = paginator.page(page)
        # If page number is valid, brings to page number.
    except PageNotAnInteger:
        page = 1
        Items = paginator.page(page)
        # If the page number is not integer, then bring to the first page. 
    except EmptyPage: 
        page = paginator.num_pages
        Items = paginator.page(page) 
        # If the page is out of the range, then bring it to the closest page that is aviable
        # i.e. if 4 is inputted it brings it to the 3rd page if there is no fourth page.
    context = {'Items' : Items, 'ItemSearch' : ItemSearch, 'paginator' : paginator}
    # Conext dictionary is used to pass in data into the template
    return render(request, 'ItemManagement/test.html', context)

def createItem(request):
    form = ItemForm()
    # setting the form as the form we made earlier.
    if request.method == "POST":
        form = ItemForm(request.POST)
        # Gets data sumbitted by post request
        # and fills out the form. 
        if form.is_valid():
            form.save()
            # If the form is valid then save it.
            return redirect('home')
    context = {'form': form}
    return render(request, 'ItemManagement/item_form.html', context)

def updateItem(request, pk):
    item = Item.objects.get(Itemid=pk)
    form = ItemForm(instance=item)
    # Here we are passing through the primary as the 
    # item id so we can update an instance of an item.
    if request.method == "POST":
        form = ItemForm(request.POST, instance=item)
        # Here we are changing the item by setting the item 
        # by the primary key.
        if form.is_valid():
            form.save()
            return redirect('home')
    context = {'form': form}
    return render(request, 'ItemManagement/item_form.html', context)

def deleteItem(request, pk):
    item = Item.objects.get(Itemid = pk)
    # same as item update but this time 
    # we are not filling out the form.
    if request.method == "POST":
        item.delete()
        return redirect('home')
    context = {'object' : item}
    return render(request, 'ItemManagement/delete_template.html', context)

def Cart(request):
    response = requests.get('http://127.0.0.1:8000/api/carts/6ff2debf-dcc6-4f34-bcf3-3f124949e165/items/')
    data = response.json()
    # Gets data from api and turns it into json format.    
    list = []
    for i in data:
        for p in i:
            if p == 'Items':
                new_dict = dict(i[p])
                del new_dict['Itemid']
                list.append(new_dict)
# Lopping through json data and getting the itemname, price and adding it to a new list.  
            elif p == 'quantity' or p == 'Sub_Total':
                list.append({p : i.get(p)})
# Adding quantity of the item in the cart and sub total to the new list.
    general_info = requests.get('http://127.0.0.1:8000/api/carts/6ff2debf-dcc6-4f34-bcf3-3f124949e165/')
    price = general_info.json()
# We can get the price by getting it from the price key.
    context = {'list' : list, 'data': data, 'price' : price}
    return render(request, 'ItemManagement/Cart.html', context)

def deleteCart(request):
    CartItems = CartItem.objects.all()
    CartItems.delete()
    return redirect('cart')


def Checkout(request):
    response = requests.get('http://127.0.0.1:8000/api/carts/6ff2debf-dcc6-4f34-bcf3-3f124949e165/items/')
    data = response.json()
    list = []
    for i in data:
        for p in i:
            if p == 'Items':
                new_dict = dict(i[p])
                del new_dict['ItemName']
                del new_dict['ItemPrice']
                list.append(new_dict)   
            elif p == 'quantity':
                list.append({p : i.get(p)})
    # Same as cart function however this time we only want id and quantity as we are changing and items 
    # quantity using it's id.

    list.append({'position' : -1 })
    # idicates the end of the list.
    for diction in list:
        x = diction.values()
        for i in x:
            if type(i) == type('str'):
                item_id = i
                # if the type is a string then we know it's the id
            elif i == -1 :
                Transaction_data = requests.get('http://127.0.0.1:8000/api/carts/6ff2debf-dcc6-4f34-bcf3-3f124949e165/')
                saved_data = Transaction_data.json()
                Transactions = Transaction(TransactionDescription = saved_data)
                Transactions.save()
                # We know it's the end of the list if it's the -1 so save the data currently in the cart
                # and make it a transaction.
            else:
                cart_item = Item.objects.get(Itemid = item_id)
                if cart_item.ItemQuantity >= i:
                    new_quantity = cart_item.ItemQuantity - i
                    Item.objects.filter(Itemid = item_id).update(ItemQuantity = new_quantity)
                # if it's not either of the two then it's the quantity so we update the quantity
                # making sure that we still have stock of the product.
                else:
                    return JsonResponse({'error': 'Invalid checkout quantity'}, status=400)
                #this error will come up if you try and sell something with no stock.

    Carts = CartItem.objects.all()
    Carts.delete()
    return redirect('cart')

def Transactions(request):
    Transactions, TransactionSearch = searchTransaction(request)
    # Same thing with item and item search. 
    page = request.GET.get('page')
    results = 10
    paginator = Paginator(Transactions, results)
    try:
        Transactions = paginator.page(page)
    except PageNotAnInteger:
        page = 1
        Transactions = paginator.page(page)
    except EmptyPage:
        page = paginator.num_pages
        Transactions = paginator.page(page)
    context = {'Transactions' : Transactions, 'TransactionSearch' : TransactionSearch, 'paginator' : paginator}
    return render(request, 'ItemManagement/Transactions.html', context)

def TransactionPage(request, pk):
    transaction = Transaction.objects.get(Transactionid = pk)
    # Here we are getting the transaction id so we can know which transaction
    # was clicked on and which we need to bring up the page for.
    context = {'transaction' : transaction}
    return render(request, 'ItemManagement/Transaction_page.html', context)