from django.db import transaction
from django.views.generic import UpdateView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy

from ..models import Product, ProductCategory

class EditProduct(PermissionRequiredMixin, UpdateView):
    permission_required = ["app.view_product", "app.change_product"]

    template_name = "edit-product.html"
    model = Product
    pk_url_kwarg = 'id'
    fields = ["name", "description", "category"]
    success_url = reverse_lazy('inventory')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        categories = ProductCategory.objects.all()
        context["categories"] = categories

        return context
