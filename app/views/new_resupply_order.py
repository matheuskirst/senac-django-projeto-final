from django.views.generic import FormView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy

from ..forms import NewResupplyOrderForm
from ..models import ResupplyOrder, ResupplyOrderItem, Supplier

class NewResupplyOrder(PermissionRequiredMixin, FormView):
    permission_required = ["app.add_resupplyorder"]

    template_name = "new-resupply-order.html"
    form_class = NewResupplyOrderForm
    success_url = reverse_lazy('resupply-orders')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        suppliers = Supplier.objects.all()

        context["suppliers"] = suppliers

        return context
