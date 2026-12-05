from django.db import models
from django.db.models import Case, F, When, Value
from django.core.validators import MinLengthValidator, ProhibitNullCharactersValidator

from ..enums import StockLevelStatus
from ..models import Category, Brand

class Product(models.Model):
    name = models.CharField(
        max_length=100,
        validators=[
            MinLengthValidator(1, message="O campo deve conter pelo menos 1 caractere."),
            ProhibitNullCharactersValidator(message="Caracteres nulos não são permitidos.")
        ],
        unique=True,
        error_messages={"unique": "Produto com este nome já existe."}
    )
    description = models.CharField(
        max_length=200,
        null=True,
        blank=True
    )

    sku = models.CharField(max_length=40, unique=True)
    stock_quantity = models.PositiveIntegerField(default=0)
    reorder_point = models.PositiveIntegerField(default=10)

    category = models.ForeignKey(Category, null=True, on_delete=models.SET_NULL)
    brand = models.ForeignKey(Brand, null=True, on_delete=models.SET_NULL)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    stock_status = models.GeneratedField(
        expression=Case(
            When(stock_quantity=0, then=Value(StockLevelStatus.OUT_OF_STOCK.value)),
            When(stock_quantity__lt=F("reorder_point"), then=Value(StockLevelStatus.LOW_STOCK.value)),
            default=Value(StockLevelStatus.IN_STOCK.value),
            output_field=models.IntegerField()
        ),
        output_field=models.IntegerField(choices=StockLevelStatus.choices),
        db_persist=True
    )

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name}: {self.stock_quantity}"

    @property
    def stock_status_label(self) -> str:
        if self.stock_status is None:
            return ""
        return StockLevelStatus(self.stock_status).label

    @property
    def is_low_stock(self) -> bool:
        return self.stock_status == StockLevelStatus.LOW_STOCK

    @property
    def is_out_of_stock(self) -> bool:
        return self.stock_status == StockLevelStatus.OUT_OF_STOCK
