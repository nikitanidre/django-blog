from django.shortcuts import render
from .models import Employee

def search_name(request, lookup):
    query = request.GET.get('q', '')

    if lookup == 'startswith':
        employees = Employee.objects.filter(fname__startswith=query)
    elif lookup == 'contains':
        employees = Employee.objects.filter(fname__contains=query)
    else:
        employees = Employee.objects.none()

    return render(request, 'employee.html', {'employees': employees})


def search_age(request, lookup):
    query = request.GET.get('q', '')

    if lookup == 'lte':
        employees = Employee.objects.filter(age__lte=query)
    else:
        employees = Employee.objects.none()

    return render(request, 'employee.html', {'employees': employees})
