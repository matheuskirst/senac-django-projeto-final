from django.db import transaction
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.models import Group
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.views.generic import FormView

from ...forms import RegisterEmployeeForm
from ...models import EmployeeProfile

class CreateEmployeeView(PermissionRequiredMixin, FormView):
    permission_required = ["app.add_employeeprofile"]

    template_name = "personnel/create_employee.html"
    form_class = RegisterEmployeeForm
    success_url = reverse_lazy('personnel')

    def form_valid(self, form: RegisterEmployeeForm):
        User = get_user_model()

        with transaction.atomic():
            employee: EmployeeProfile = form.save(commit=False)

            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password'],
                is_employee = True
            )

            employee.user = user
            employee.save()
            user.groups.add(form.cleaned_data['role'])

        return HttpResponseRedirect(self.get_success_url())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        roles = Group.objects.all()
        context["roles"] = roles

        return context
