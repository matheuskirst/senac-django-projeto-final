from django.db.models import Q
from django.views.generic import ListView
from django.contrib.auth.mixins import PermissionRequiredMixin

from ..models import StockLevel, ProductCategory

class InventoryList(PermissionRequiredMixin, ListView):
    permission_required = ["app.view_warehouse"]

    template_name = "pages/manager/inventory.html"
    model = StockLevel
    context_object_name = "inventory"

    def get_queryset(self):
        search_query = self.request.GET.get(key="search", default="").strip()
        selected_category = self.request.GET.get(key="categories", default="")

        inventory = StockLevel.objects.all()

        if search_query:
            inventory = inventory.filter(
                Q(product__name__icontains=search_query)
                |Q(product__location__icontains=search_query)
            )

        try:
            inventory = inventory.filter(category__pk=int(selected_category))
        except:
            pass

        return inventory

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        search_query = self.request.GET.get(key="search", default="").strip()
        selected_category = self.request.GET.get(key="categories", default="")

        last_search = {
            "search_field": search_query ,
            "categories": selected_category
        }

        categories = ProductCategory.objects.all()
        context["categories"] = categories
        context["search"] = last_search

        return context
