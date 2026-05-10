from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ProfileForm
from cart.cart_service import get_cart


@login_required
def profile_view(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль успешно обновлён!')
            return redirect('users:profile')
    else:
        form = ProfileForm(instance=request.user)

    # Получаем данные для статистики
    cart = get_cart(request)
    cart_count = cart.total_items if cart else 0

    context = {
        'form': form,
        'cart_items_count': cart_count,
        'orders_count': 0,  # Позже замените на реальное количество заказов
    }
    return render(request, 'users/profile.html', context)