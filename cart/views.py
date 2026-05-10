from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import View, TemplateView
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from products.models import Product
from . import cart_service

@method_decorator(login_required, name='dispatch')
class CartDetailView(TemplateView):
    template_name = 'cart/detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cart'] = cart_service.get_cart(self.request)
        return context

@login_required
def cart_add(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    cart = cart_service.get_cart(request)
    quantity = request.POST.get('quantity', 1)
    try:
        quantity = float(quantity)
    except ValueError:
        quantity = 1
    cart_service.add_to_cart(cart, product, quantity)
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'total_items': cart.total_items})
    return redirect('cart:cart_detail')

@login_required
def cart_update(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    cart = cart_service.get_cart(request)
    quantity = request.POST.get('quantity')
    try:
        quantity = float(quantity)
    except (ValueError, TypeError):
        return JsonResponse({'success': False}, status=400)
    cart_service.update_cart_item(cart, product, quantity)
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'item_total': float(cart.total_price), 'total_items': float(cart.total_items)})
    return redirect('cart:cart_detail')

@login_required
def cart_remove(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    cart = cart_service.get_cart(request)
    cart_service.update_cart_item(cart, product, 0)
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True})
    return redirect('cart:cart_detail')