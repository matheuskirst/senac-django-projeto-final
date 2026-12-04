from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views.generic import DetailView

from ..models import ResupplyOrder

class ResupplyCheckinOrder(PermissionRequiredMixin, DetailView):

    permission_required = "app.view_resupplyorder"

    model = ResupplyOrder
    pk_url_kwarg = "order_id"

    template_name = "partials/resupply-checkin-order.html"
    context_object_name = "order"

    def get_queryset(self):
        return super().get_queryset().prefetch_related(
            "items__product"
        )
