from django.contrib import messages
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.db import transaction
from django.shortcuts import redirect
from django.views.generic import CreateView
from django.urls import reverse_lazy

from ...models import Product, ResupplyOrder, ResupplyOrderItem
from ...enums import ResupplyOrderStatus


class CreateResupplyView(PermissionRequiredMixin, CreateView):
    permission_required = "app.add_resupplyorder"

    model = ResupplyOrder
    fields = []
    template_name = "resupply/create_resupply.html"
    success_url = reverse_lazy("resupply")

    def form_valid(self, form):
        product_ids = self.request.POST.getlist("product_ids")

        if not product_ids:
            messages.error(self.request, "Adicione pelo menos um produto.")
            return redirect(self.success_url)

        try:
            with transaction.atomic():

                products = Product.objects.filter(
                    pk__in=set(product_ids)
                )

                if products.count() != len(set(product_ids)):
                    messages.error(self.request, "Um ou mais produtos são inválidos.")
                    return redirect(self.success_url)

                order: ResupplyOrder = form.save(commit=False)
                order.user = self.request.user
                order.status = ResupplyOrderStatus.PENDING
                order.save()

                items = []

                for product in products:
                    quantity = int(
                        self.request.POST.get(
                            f"quantity_{product.pk}", 0
                        )
                    )

                    if quantity <= 0:
                        raise ValueError("Quantidade inválida.")

                    items.append(
                        ResupplyOrderItem(
                            order=order,
                            product=product,
                            quantity=quantity
                        )
                    )

                ResupplyOrderItem.objects.bulk_create(items)

            messages.success(
                self.request,
                "Pedido de reabastecimento criado com sucesso!"
            )

            return redirect(self.success_url)

        except (ValueError, TypeError):
            messages.error(self.request, "Verifique as quantidades informadas.")
            return redirect(self.success_url)
