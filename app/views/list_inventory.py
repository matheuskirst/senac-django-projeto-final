from django.db.models import Q
from django.views.generic import ListView
from django.contrib.auth.mixins import PermissionRequiredMixin

from ..enums import StockLevelStatus
from ..models import StockLevel, ProductCategory

class ListInventory(PermissionRequiredMixin, ListView):
    permission_required = ["app.view_stocklevel"]

    template_name = "inventory.html"
    model = StockLevel
    context_object_name = "inventory"

    def get_queryset(self):
        search_query = self.request.GET.get(key="search", default="").strip()
        selected_category = self.request.GET.get(key="category", default="")
        selected_status = self.request.GET.get(key="status", default="")

        inventory = StockLevel.objects.all()

        if search_query:
            inventory = inventory.filter(
                Q(product__name__icontains=search_query)
                |Q(sku__icontains=search_query)
            )

        try:
            inventory = inventory.filter(product__category__pk=int(selected_category))
        except:
            pass

        try:
            inventory = inventory.filter(stock_status=int(selected_status))
        except:
            pass

        return inventory

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        search_query = self.request.GET.get(key="search", default="").strip()
        selected_category = self.request.GET.get(key="category", default="")
        selected_status = self.request.GET.get(key="status", default="")

        last_search = {
            "search_field": search_query ,
            "category": selected_category,
            "status": selected_status
        }

        categories = ProductCategory.objects.all()
        context["StockLevelStatus"] = StockLevelStatus
        context["categories"] = categories
        context["search"] = last_search

        return context
