from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views.generic import ListView

from ...enums import ResupplyOrderStatus
from ...models import ResupplyOrder

class ResupplyOrdersView(PermissionRequiredMixin, ListView):
    permission_required = "app.view_resupplyorder"

    template_name = "resupply/resupply_orders.html"
    model = ResupplyOrder
    context_object_name = "orders"

    def get_queryset(self):
        orders = super().get_queryset()
        filter_status = self.request.GET.get(key="status", default="")

        try:
            orders = orders.filter(status=int(filter_status))
        except:
            pass

        return orders

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        last_filter_status = self.request.GET.get(key="status", default="")

        context["ResupplyOrderStatus"] = ResupplyOrderStatus
        context["last_status"] = last_filter_status

        return context
