from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views.generic import UpdateView
from django.shortcuts import get_object_or_404
from django.http import HttpResponseBadRequest
from django.utils import timezone

from ..models import ResupplyOrderItem

class ValidateResupplyItem(PermissionRequiredMixin, UpdateView):

    permission_required = "app.change_resupplyorderitem"

    model = ResupplyOrderItem
    pk_url_kwarg = "item_id"

    http_method_names = ["post"]

    def post(self, request, *args, **kwargs):

        self.object = self.get_object()

        if self.object.is_validated:
            return HttpResponseBadRequest(
                "Este item já foi validado."
            )

        try:
            counted_quantity = int(
                request.POST.get("counted_quantity", "")
            )

            if counted_quantity < 0:
                raise ValueError

        except (ValueError, TypeError):
            return HttpResponseBadRequest(
                "Quantidade inválida."
            )

        self.object.counted_quantity = counted_quantity
        self.object.is_validated = True
        self.object.validated_at = timezone.now()

        self.object.save(
            update_fields=[
                "counted_quantity",
                "is_validated",
                "validated_at"
            ]
        )

        return self.render_to_response({
            "item": self.object
        })

    def get_object(self, queryset=None):
        return get_object_or_404(
            ResupplyOrderItem.objects.select_related(
                "order",
                "product"
            ),
            pk=self.kwargs["item_id"],
            order_id=self.kwargs["order_id"]
        )

    def render_to_response(self, context, **response_kwargs):
        from django.shortcuts import render

        return render(
            self.request,
            "partials/resupply-checkin-item.html",
            context,
            **response_kwargs
        )