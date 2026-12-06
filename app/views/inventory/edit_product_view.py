from django.db import transaction
from django.views.generic import UpdateView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect

from ...enums import MovementType
from ...models import Product, Category, Brand, InventoryRecord

class EditProductView(PermissionRequiredMixin, UpdateView):
    permission_required = ["app.view_product", "app.change_product"]

    template_name = "inventory/edit_product.html"
    model = Product
    pk_url_kwarg = 'id'
    fields = ["name", "category", "brand", "description", "stock_quantity", "reorder_point"]
    success_url = reverse_lazy('inventory')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        categories = Category.objects.all()
        brands = Brand.objects.all()
        context["categories"] = categories
        context["brands"] = brands

        return context

    def form_valid(self, form):

        if form.has_changed():
            with transaction.atomic():
                product: Product = form.save()
                old_quantity = form.initial.get('stock_quantity')
                new_quantity = form.cleaned_data.get('stock_quantity')

                quantity_difference = new_quantity - old_quantity

                if quantity_difference == 0:
                    return HttpResponseRedirect(self.get_success_url())
                elif quantity_difference > 0:
                    movement_type = MovementType.ADDED_ADJUSTMENT
                elif quantity_difference < 0:
                    movement_type = MovementType.REMOVED_ADJUSTMENT

                quantity_absolute = abs(quantity_difference)

                InventoryRecord.objects.create(
                    product=product,
                    movement_type=movement_type,
                    quantity=quantity_absolute,
                    user=self.request.user
                )

        return HttpResponseRedirect(self.get_success_url())
