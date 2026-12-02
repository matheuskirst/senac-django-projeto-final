from django.db import transaction
from django.views.generic import UpdateView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect

from ..enums import MovementType
from ..models import StockLevel, StockMovement

class EditStock(PermissionRequiredMixin, UpdateView):
    permission_required = ["app.change_stocklevel"]

    template_name = "edit-stock.html"
    model = StockLevel
    pk_url_kwarg = 'id'
    fields = ["quantity", "reorder_point"]
    success_url = reverse_lazy('inventory')
    context_object_name = "stock_level"

    def form_valid(self, form):

        if form.has_changed():
            with transaction.atomic():
                new_stock_level: StockLevel = form.save()
                old_stock: StockLevel = self.get_object()
                old_quantity = old_stock.quantity
                new_quantity = form.cleaned_data.get('quantity')

                quantity_difference = new_quantity - old_quantity

                if quantity_difference == 0:
                    return HttpResponseRedirect(self.get_success_url())
                elif quantity_difference > 0:
                    movement_type = MovementType.ADDED_ADJUSTMENT
                elif quantity_difference < 0:
                    movement_type = MovementType.REMOVED_ADJUSTMENT

                quantity_absolute = abs(quantity_difference)

                StockMovement.objects.create(
                    product=new_stock_level.product,
                    movement_type=movement_type,
                    quantity=quantity_absolute,
                )

        return HttpResponseRedirect(self.get_success_url())
