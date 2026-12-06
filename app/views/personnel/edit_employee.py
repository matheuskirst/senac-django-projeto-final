from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.models import Group
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.views.generic import UpdateView
from django.db import transaction

from ...forms import EditEmployeeForm
from ...models import EmployeeProfile

class EditEmployeeView(PermissionRequiredMixin, UpdateView):
    permission_required = ["app.view_employeeprofile", "app.change_employeeprofile"]

    template_name = "personnel/edit_employee.html"
    model = EmployeeProfile
    form_class = EditEmployeeForm
    pk_url_kwarg = 'id'
    context_object_name = "employee"
    success_url = reverse_lazy('personnel')

    def form_valid(self, form: EditEmployeeForm):
        with transaction.atomic():
            new_roles = form.cleaned_data["roles"]
            employee: EmployeeProfile = form.save(commit=False)

            employee.user.groups.clear()
            if new_roles:
                employee.user.groups.add(*new_roles)

            employee.save()

        return HttpResponseRedirect(self.get_success_url())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        employee: EmployeeProfile = self.get_object()

        employee_roles = employee.user.groups.all()
        available_roles = Group.objects.exclude(user=employee.user)

        context["employee_roles"] = employee_roles
        context["available_roles"] = available_roles

        return context
