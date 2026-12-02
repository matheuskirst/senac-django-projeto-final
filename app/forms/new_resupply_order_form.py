from django import forms

from ..models import ResupplyOrder, Supplier, Product

class NewResupplyOrderForm(forms.ModelForm):
    supplier = forms.ModelChoiceField(
        queryset=Supplier.objects.all()
    )

    products = forms.ModelMultipleChoiceField(
        queryset=Product.objects.all(),
        required=True
    )

    class Meta:
        model = ResupplyOrder
        fields = []
