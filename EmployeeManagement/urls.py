from django.urls import path
from . import views

urlpatterns = [
    path('', views.Employees, name='Employee-Home'),

    path('create-employee/', views.createEmployee , name='create-employee'),

    path('employee-page/<str:pk>/', views.EmployeePage, name='Employee-Page'),

    path('update-employee/<str:pk>/', views.updateEmployee, name='update-employee'),

    path('delete-employee/<str:pk>/', views.deleteEmployee, name='delete-employee')
]


