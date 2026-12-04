from django.conf import settings
from django.db import models

from ..models import Product
from ..enums import MovementType

class InventoryRecord(models.Model):
    product = models.ForeignKey(Product, on_delete=models.RESTRICT, related_name="movements")
    movement_type = models.IntegerField(
        choices=MovementType.choices,
        default=MovementType.RECEIVED_FROM_SUPPLIER
    )
    quantity = models.PositiveIntegerField(default=0)

    description = models.CharField(
        max_length=200,
        null=True,
        blank=True
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)

    created_at = models.DateTimeField(auto_now_add=True)
