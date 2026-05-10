from django import forms
from .models import CustomUser
import re


class ProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'first_name', 'last_name', 'phone', 'address']

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '')
        # Убираем всё, кроме цифр
        phone = re.sub(r'\D', '', phone)
        # Если пусто — ок, если есть цифры — проверяем длину
        if phone and len(phone) < 11:
            raise forms.ValidationError('Номер телефона должен содержать 11 цифр (8 + 10 цифр номера)')
        return phone