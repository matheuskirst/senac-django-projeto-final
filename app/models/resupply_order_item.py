from django.db import models

from ..models import Product, ResupplyOrder

class ResupplyOrderItem(models.Model):
    order = models.ForeignKey(
        ResupplyOrder,
        on_delete=models.CASCADE,
        related_name="items"
    )
    product = models.ForeignKey(Product, on_delete=models.PROTECT)

    quantity = models.PositiveIntegerField()
    counted_quantity = models.PositiveIntegerField(null=True, blank=True)

    is_validated = models.BooleanField(default=False)
    validate_at = models.DateTimeField(null=True, blank=True)
