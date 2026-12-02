from django.db import transaction
from django.views.generic import FormView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect

from ..forms import RegisterProductForm
from ..models import Product, ProductCategory, StockLevel

class RegisterProduct(PermissionRequiredMixin, FormView):
    permission_required = ["app.add_product"]

    template_name = "register-product.html"
    form_class = RegisterProductForm
    success_url = reverse_lazy('inventory')

    def form_valid(self, form: RegisterProductForm):
        with transaction.atomic():
            product: Product = form.save(commit=False)
            category: ProductCategory = form.cleaned_data["category"]

            product.category = category
            product.save()
            
            StockLevel.objects.create(
                product = product
            )

        return HttpResponseRedirect(self.get_success_url())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        categories = ProductCategory.objects.all()
        context["categories"] = categories

        return context
