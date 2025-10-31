from .models import Employee, Tag
from django.db.models import Q

def searchEmployees(request):  
    EmployeeSearch = ''
    if request.GET.get('EmployeeSearch'):
        EmployeeSearch = request.GET.get('EmployeeSearch')

    tags = Tag.objects.filter(Position__icontains = EmployeeSearch)

    
    Empolyees = Employee.objects.distinct().filter(
        Q(EmployeeName__icontains=EmployeeSearch) |
        Q(Salary__icontains=EmployeeSearch) |
        Q(tags__in = tags)
        )
    return Empolyees , EmployeeSearch
# Talk about the duplicate stuff so you had to add distinct in the filter.