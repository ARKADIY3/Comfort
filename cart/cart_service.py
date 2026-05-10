from .models import Cart, CartItem
from products.models import Product

def get_cart(request):
    """Получить или создать корзину для текущего пользователя/сессии."""
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
        # Объединим с сессионной корзиной, если она есть
        session_key = request.session.session_key
        if session_key:
            session_cart = Cart.objects.filter(session_key=session_key, user__isnull=True).first()
            if session_cart:
                merge_carts(session_cart, cart)
                session_cart.delete()
        return cart
    else:
        # Создаем сессию, если её ещё нет
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        cart, _ = Cart.objects.get_or_create(session_key=session_key, user__isnull=True)
        return cart

def merge_carts(source_cart, target_cart):
    """Перенос элементов из source_cart в target_cart."""
    for item in source_cart.items.all():
        existing = target_cart.items.filter(product=item.product).first()
        if existing:
            existing.quantity = item.quantity  # или existing.quantity + item.quantity
            existing.save()
        else:
            item.cart = target_cart
            item.save()

def add_to_cart(cart, product, quantity=1):
    """Добавить товар в корзину или увеличить количество, если уже есть."""
    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': quantity}
    )
    if not created:
        item.quantity = quantity  # или item.quantity + quantity, зависит от поведения
        item.save()
    return item

def update_cart_item(cart, product, quantity):
    """Изменить количество товара в корзине."""
    if quantity <= 0:
        CartItem.objects.filter(cart=cart, product=product).delete()
    else:
        CartItem.objects.filter(cart=cart, product=product).update(quantity=quantity)

def clear_cart(cart):
    cart.items.all().delete()