from django.db.models import Q
from django.views.generic import ListView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.models import Group

from ..models import Warehouse

class Warehouses(PermissionRequiredMixin, ListView):
    permission_required = ["app.view_warehouse"]

    template_name = "pages/administrator/warehouses.html"
    model = Warehouse
    context_object_name = "warehouses"

    def get_queryset(self):
        warehouses = super().get_queryset()
        search_query = self.request.GET.get(key="search", default="").strip()

        if search_query:
            warehouses = warehouses.filter(
                Q(name__icontains=search_query)
                |Q(manager__first_name__icontains=search_query)
                |Q(manager__last_name__icontains=search_query)
                |Q(address__icontains=search_query)
            )

        return warehouses
