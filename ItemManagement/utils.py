from .models import Item, Transaction
from django.db.models import Q

def searchItems(request):  
    ItemSearch = ''
    if request.GET.get('ItemSearch'):
        ItemSearch = request.GET.get('ItemSearch')
        # Gets the item search inputted from the web 
        # Then it locates it to a variable. 
    Items = Item.objects.filter(ItemName__icontains=ItemSearch)
    # Filters the search from the items through the database.
    return Items , ItemSearch

def searchTransaction(request):
    # Same functionality as searchItems.
    TransactionSearch = ''
    if request.GET.get('TransactionSearch'):
        TransactionSearch = request.GET.get('TransactionSearch')
    Transactions = Transaction.objects.distinct().filter(
        Q(Transactionid__icontains = TransactionSearch) |
        Q(created__icontains = TransactionSearch)
    )
    return Transactions, TransactionSearch