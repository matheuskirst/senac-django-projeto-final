from django import forms

from ..models import Product, Category, Brand

class RegisterProductForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.all()
    )

    brand = forms.ModelChoiceField(
        queryset=Brand.objects.all()
    )

    class Meta:
        model = Product
        fields = [
            'name',
            'description',
        ]
