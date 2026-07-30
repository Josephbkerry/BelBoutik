from django import forms
from .models import Order

class OrderCreateForm(forms.ModelForm):
    """
    Formulaire sécurisé pour la création d'une commande.
    """
    class Meta:
        model = Order
        fields = ['address', 'phone']
        widgets = {
            'address': forms.TextInput(attrs={
                'class': 'form-control border-start-0 rounded-end-3',
                'placeholder': 'Ex: Rue Cappois, Les Cayes',
                'required': 'required'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control border-start-0 rounded-end-3',
                'placeholder': 'Ex: +509 3700 0000',
                'required': 'required'
            }),
        }