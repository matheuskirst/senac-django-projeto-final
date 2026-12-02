from django import forms

from ..models import Product, ProductCategory

class RegisterProductForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=ProductCategory.objects.all()
    )

    class Meta:
        model = Product
        fields = [
            'name',
            'description',
        ]
