from django.db.models import Q
from django.views.generic import ListView
from django.contrib.auth.mixins import PermissionRequiredMixin

from ..enums import MovementType
from ..models import StockMovement

class ListInventoryHistory(PermissionRequiredMixin, ListView):
    permission_required = ["app.view_stockmovement"]

    template_name = "history.html"
    model = StockMovement
    context_object_name = "history"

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
