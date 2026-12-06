from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.db.models import Q

from ...models import Product

class SearchProductsView(LoginRequiredMixin, ListView):
    template_name = "inventory/search-products.html"
    model = Product
    context_object_name = "products"

    def get_queryset(self):
        products = None
        search = self.request.GET.get(key="products", default="").strip()

        if search:
            products = Product.objects.filter(
                Q(name__icontains=search)
                |Q(sku__icontains=search)
            )

        return products
