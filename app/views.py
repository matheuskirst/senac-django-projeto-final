from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse
from django.db.models import Q
from django.contrib.auth.models import Group

from .groups import ADMINISTRATOR_GROUP, MANAGER_GROUP, OPERATOR_GROUP
from .models import EmployeeProfile, Warehouse, WarehouseItem

def dashboard(request: HttpRequest) -> HttpResponse:
    user = request.user

    if user.groups.filter(name=ADMINISTRATOR_GROUP).exists():
        template_name = "dashboards/administrator.html"
    elif user.groups.filter(name=MANAGER_GROUP).exists():
        template_name = "dashboards/manager.html"
    elif user.groups.filter(name=OPERATOR_GROUP).exists():
        template_name = "dashboards/operator.html"

    return render(request, "dashboard.html")

def warehouse(request: HttpRequest, id: int) -> HttpResponse:
    template = 'pages/manager/warehouse.html'

    warehouse = Warehouse.objects.get(pk=id)

    context = {
        "warehouse": warehouse,
    }

    return render(request, template, context)

def inventory(request: HttpRequest, id: int) -> HttpResponse:
    template = 'pages/manager/inventory.html'

    warehouse = Warehouse.objects.get(pk=id)
    inventory = WarehouseItem.objects.filter(facility__id=id)

    context = {
        "warehouse": warehouse,
        "inventory": inventory,
    }

    return render(request, template, context)

def check_order(request: HttpRequest) -> HttpResponse:
    return render(request, 'pages/operator/check-order.html')
