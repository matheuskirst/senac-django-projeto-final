from django.db import transaction
from django.views.generic import FormView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect

from ...forms import RegisterProductForm
from ...models import Product, Category, Brand

class CreateProductView(PermissionRequiredMixin, FormView):
    permission_required = ["app.add_product"]

    template_name = "inventory/create_product.html"
    form_class = RegisterProductForm
    success_url = reverse_lazy('inventory')

    def form_valid(self, form: RegisterProductForm):
        with transaction.atomic():
            product: Product = form.save()
            category: Category = form.cleaned_data["category"]
            brand: Brand = form.cleaned_data["brand"]

            product_id: int = product.pk
            print(product_id)
            sku = f"{category.code}-{brand.code}-{product_id:05d}"
    
            product.sku = sku
            product.category = category
            product.brand = brand
            product.save()
            
        return HttpResponseRedirect(self.get_success_url())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        categories = Category.objects.all()
        brands = Brand.objects.all()
        context["categories"] = categories
        context["brands"] = brands

        return context
