from django.db.models import Q
from django.views.generic import ListView
from django.contrib.auth.mixins import PermissionRequiredMixin

from ..models import Product, ProductCategory

class ListProduct(PermissionRequiredMixin, ListView):
    permission_required = ["app.view_product"]

    template_name = "products.html"
    model = Product
    context_object_name = "products"

    def get_queryset(self):
        search_query = self.request.GET.get(key="search", default="").strip()
        selected_category = self.request.GET.get(key="category", default="")

        products = Product.objects.all()

        if search_query:
            products = products.filter(
                Q(name__icontains=search_query)
            )

        try:
            products = products.filter(category__pk=int(selected_category))
        except:
            pass

        return products

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        search_query = self.request.GET.get(key="search", default="").strip()
        selected_category = self.request.GET.get(key="category", default="")

        last_search = {
            "search_field": search_query ,
            "category": selected_category
        }

        categories = ProductCategory.objects.all()
        context["categories"] = categories
        context["search"] = last_search

        return context
