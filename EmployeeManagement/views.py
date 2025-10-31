from django.shortcuts import render, redirect
from . models import Employee
from . utils import searchEmployees
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from . forms import EmployeeForm
# Create your views here.

def Employees(request):
    Employees , EmployeeSearch = searchEmployees(request)
    # Same functionality as Item view
    page = request.GET.get('page')
    results = 9
    paginator = Paginator(Employees, results)
    try:
        Employees = paginator.page(page)
    except PageNotAnInteger:
        page = 1
        Employees = paginator.page(page)
    except EmptyPage:
        page = paginator.num_pages
        Employees = paginator.page(page)

    context = {'Employees' : Employees , 'EmployeeSearch' : EmployeeSearch, 'paginator' : paginator }
    return render(request, 'EmployeeManagement/EmployeeHome.html', context)


def createEmployee(request):
    form = EmployeeForm()
    if request.method == "POST":
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('Employee-Home')
    context = {'form': form}
    return render(request, 'EmployeeManagement/employee_form.html', context)

def EmployeePage(request, pk):
    employee = Employee.objects.get(EmployeeId = pk)
    # Getting employee from id from the button in front end.
    context ={'employee':employee}
    return render(request, 'EmployeeManagement/Employee_Page.html',context)

def updateEmployee(request, pk):
    employee = Employee.objects.get(EmployeeId=pk)
    form = EmployeeForm(instance=employee)

    if request.method == "POST":
        form = EmployeeForm(request.POST, request.FILES, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('Employee-Home')
    context = {'form': form}
    return render(request, 'EmployeeManagement/employee_form.html', context)

def deleteEmployee(request, pk):
    employee = Employee.objects.get(EmployeeId=pk)
    if request.method == "POST":
        employee.delete()
        return redirect('Employee-Home')
    context = {'object' : employee}
    return render(request, 'ItemManagement/delete_template.html', context)

