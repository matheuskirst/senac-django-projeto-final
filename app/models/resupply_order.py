from django.conf import settings
from django.db import models

from ..enums import ResupplyOrderStatus

class ResupplyOrder(models.Model):
    status = models.IntegerField(
        choices=ResupplyOrderStatus.choices,
        default=ResupplyOrderStatus.PENDING
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    order_date = models.DateTimeField(auto_now_add=True)
