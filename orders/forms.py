from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['first_name', 'last_name', 'email', 'phone', 'address']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'Ваше имя', 'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Ваша фамилия', 'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'placeholder': 'your@email.com', 'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'placeholder': '8(XXX)XXX-XX-XX', 'class': 'form-control'}),
            'address': forms.Textarea(attrs={'placeholder': 'Город, улица, дом, квартира', 'class': 'form-control', 'rows': 3}),
        }