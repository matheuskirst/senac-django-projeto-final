from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views.generic import TemplateView
from django.urls import reverse

class ResupplyCheckin(PermissionRequiredMixin, TemplateView):

    permission_required = "app.view_resupplyorder"

    template_name = "resupply-checkin.html"
