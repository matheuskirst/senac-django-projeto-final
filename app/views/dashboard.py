from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.views.generic import TemplateView
from django.db.models import Count

from ..enums import ResupplyOrderStatus
from ..models import EmployeeProfile, Product, ResupplyOrder

class Dashboard(LoginRequiredMixin, TemplateView):
    template_name = "dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        User = get_user_model()

        context["personnel_count"] = None
        context["in_stock_count"] = None
        context["resupply_pending"] = None

        if self.request.user.has_perm("app.view_employeeprofile"):
            total = EmployeeProfile.objects.count()
            group_counts = (
                User.objects
                .filter(is_employee=True)
                .values('groups__name')
                .annotate(total=Count("id"))
            )

            context["personnel_count"] = {
                "total": total,
                "roles": group_counts
            }

        if self.request.user.has_perm("app.view_product"):
            in_stock_count = Product.objects.count()
            context["in_stock_count"] = in_stock_count

        if self.request.user.has_perm("app.view_resupplyorder"):
            resupply_pending = ResupplyOrder.objects.filter(status=ResupplyOrderStatus.PENDING).count()
            context["resupply_pending"] = resupply_pending

        return context
