from django.forms import ModelForm, widgets
from django import forms
from .models import Item

class ItemForm(ModelForm):
    class Meta:
        model = Item
        fields = ['ItemName', 'ItemPrice', 'ItemQuantity']
        # Defining the meta class, we need to define what class
        # the form is based on and what fields we want to change.
    def __init__(self,*args, **kwargs):
        super(ItemForm, self).__init__(*args, **kwargs)
        self.fields['ItemName'].widget.attrs.update({'class':'fieldName'})

        self.fields['ItemPrice'].widget.attrs.update({'class':'fieldPrice'})

        self.fields['ItemQuantity'].widget.attrs.update({'class':'fieldQuantity'})
        # Here we are changing the css class for each of the fields so I can 
        # style them.