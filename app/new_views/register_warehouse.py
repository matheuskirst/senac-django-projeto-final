from django.views.generic import CreateView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy

from ..models import Warehouse, EmployeeProfile
from ..groups import MANAGER_GROUP

class RegisterWarehouse(PermissionRequiredMixin, CreateView):
    permission_required = ["app.add_warehouse"]

    template_name = "pages/administrator/register-warehouse.html"
    model = Warehouse
    fields = ['name', 'address', 'manager']
    success_url = reverse_lazy('warehouses')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        managers = EmployeeProfile.objects.filter(
            user__groups__name=MANAGER_GROUP,
            user__is_employee=True
        ).select_related('user')

        context["managers"] = managers

        return context
