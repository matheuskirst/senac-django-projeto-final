from django.db.models import Q
from django.views.generic import ListView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.models import Group

from ..models import EmployeeProfile

class PersonnelList(PermissionRequiredMixin, ListView):
    permission_required = ["app.view_employeeprofile"]

    template_name = "pages/administrator/personnel.html"
    model = EmployeeProfile
    context_object_name = "personnel"

    def get_queryset(self):
        personnel = super().get_queryset()
        search_query = self.request.GET.get(key="search", default="").strip()
        selected_role = self.request.GET.get(key="roles", default="")

        if search_query:
            personnel = personnel.filter(
                Q(first_name__icontains=search_query)
                |Q(last_name__icontains=search_query)
                |Q(cpf__icontains=search_query)
            )

        try:
            personnel = personnel.filter(user__groups__pk=int(selected_role))
        except:
            pass

        return personnel

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        search_query = self.request.GET.get(key="search", default="").strip()
        selected_roles = self.request.GET.get(key="roles", default="")

        last_search = {
            "search_field": search_query ,
            "role": selected_roles
        }

        roles = Group.objects.all()
        context["roles"] = roles
        context["search"] = last_search

        return context
