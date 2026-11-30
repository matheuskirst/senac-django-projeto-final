from django.views.generic import CreateView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy

from ..models import Product, ProductCategory

class RegisterProduct(PermissionRequiredMixin, CreateView):
    permission_required = ["app.add_product"]

    template_name = "pages/manager/register-product.html"
    model = Product
    fields = ['name', 'description']
    success_url = reverse_lazy('dashboard')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        categories = ProductCategory.objects.all()
        context["categories"] = categories

        return context
