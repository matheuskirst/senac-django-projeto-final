from django.contrib import messages
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.db import transaction
from django.shortcuts import redirect
from django.views.generic import DeleteView
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect

from ..models import EmployeeProfile

class DeleteEmployee(PermissionRequiredMixin, DeleteView):
    permission_required = "app.delete_employeeprofile"

    model = EmployeeProfile
    fields = []
    template_name = "create-resupply.html"
    pk_url_kwarg = "id"
    success_url = reverse_lazy("personnel")
