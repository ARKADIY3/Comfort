from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from .forms import ProfileForm
from cart.cart_service import get_cart
from orders.models import Order


@login_required
def profile_view(request):
    # Обработка смены пароля
    if request.method == 'POST' and 'change_password' in request.POST:
        old_password = request.POST.get('oldpassword')
        new_password1 = request.POST.get('password1')
        new_password2 = request.POST.get('password2')

        if not check_password(old_password, request.user.password):
            messages.error(request, 'Текущий пароль введён неверно.')
        elif new_password1 != new_password2:
            messages.error(request, 'Новые пароли не совпадают.')
        elif len(new_password1) < 6:
            messages.error(request, 'Пароль должен содержать минимум 6 символов.')
        else:
            request.user.set_password(new_password1)
            request.user.save()
            messages.success(request, 'Пароль успешно изменён! Войдите с новым паролем.')
            return redirect('account_login')

    # Обработка профиля
    elif request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль успешно обновлён!')
            return redirect('users:profile')
    else:
        form = ProfileForm(instance=request.user)

    cart = get_cart(request)
    cart_count = cart.total_products if cart else 0
    orders_count = Order.objects.filter(user=request.user).count()
    recent_orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]

    context = {
        'form': form,
        'cart_items_count': cart_count,
        'orders_count': orders_count,
        'recent_orders': recent_orders,
    }
    return render(request, 'users/profile.html', context)