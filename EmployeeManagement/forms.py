from django.forms import ModelForm, widgets
from django import forms
from .models import Employee


class EmployeeForm(ModelForm):
    class Meta:
        model = Employee
        fields = ['EmployeeName', 'EmployeePicture', 'Salary', 'Description', 'tags']
        
        widgets = {
            'tags' : forms.CheckboxSelectMultiple(), # makes tick boxes in form for tags
        }
    def __init__(self,*args, **kwargs):
        super(EmployeeForm, self).__init__(*args, **kwargs)
        self.fields['EmployeeName'].widget.attrs.update({'class':'fieldName'})

        self.fields['EmployeePicture'].widget.attrs.update({'class':'fieldPrice'})

        self.fields['Salary'].widget.attrs.update({'class':'fieldQuantity'})

        self.fields['Description'].widget.attrs.update({'class':'Description'})

        self.fields['tags'].widget.attrs.update({'class': 'addtag'})
        # Changing class css name so we can style.