from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from cart.cart_service import get_cart, clear_cart
from .forms import OrderForm
from .models import Order, OrderItem


@login_required
def checkout(request):
    cart = get_cart(request)

    if not cart.items.exists():
        messages.warning(request, 'Корзина пуста')
        return redirect('cart:cart_detail')

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.total = cart.total_price
            order.save()

            # Переносим товары из корзины в заказ
            for item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    price=item.product.price,
                    quantity=item.quantity
                )

            # Очищаем корзину
            clear_cart(cart)

            messages.success(request, f'Заказ №{order.id} успешно оформлен!')
            return redirect('orders:order_detail', order_id=order.id)
    else:
        # Заполняем форму данными пользователя
        initial = {
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
            'email': request.user.email,
            'phone': request.user.phone,
            'address': request.user.address,
        }
        form = OrderForm(initial=initial)

    return render(request, 'orders/checkout.html', {
        'form': form,
        'cart': cart,
    })


@login_required
def order_detail(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})