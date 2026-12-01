from django.views.generic import CreateView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy

from ..models import Supplier

class RegisterSupplier(PermissionRequiredMixin, CreateView):
    permission_required = ["app.add_supplier"]

    template_name = "pages/administrator/register-supplier.html"
    model = Supplier
    fields = ['company_name', 'contact_name', 'email', 'phone_number']
    success_url = reverse_lazy('dashboard')
