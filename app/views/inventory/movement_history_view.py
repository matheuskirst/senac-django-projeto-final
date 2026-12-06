from django.db.models import Q
from django.views.generic import ListView
from django.contrib.auth.mixins import PermissionRequiredMixin

from ...enums import MovementType
from ...models import InventoryRecord

class MovementHistoryView(PermissionRequiredMixin, ListView):
    permission_required = ["app.view_inventoryrecord"]

    template_name = "inventory/movement_history.html"
    model = InventoryRecord
    context_object_name = "history"

    def get_queryset(self):
        search_query = self.request.GET.get(key="search", default="").strip()
        filter_movement_type = self.request.GET.get(key="movement_type", default="")

        history = InventoryRecord.objects.all()

        if search_query:
            history = history.filter(
                Q(product__name__icontains=search_query)
                |Q(product__sku__icontains=search_query)
                |Q(description__icontains=search_query)
            )

        try:
            history = history.filter(movement_type=int(filter_movement_type))
        except:
            pass

        return history

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        search_query = self.request.GET.get(key="search", default="").strip()
        filter_movement_type = self.request.GET.get(key="movement_type", default="")

        last_search = {
            "search_field": search_query ,
            "movement_type": filter_movement_type
        }

        context["MovementType"] = MovementType
        context["search"] = last_search

        return context
