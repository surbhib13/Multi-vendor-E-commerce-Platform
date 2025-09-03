# from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
# from products.models import Product
from django.contrib import messages
from .models import Order, OrderItem

# @login_required
# def add_to_cart(request, pk):
#     product = get_object_or_404(Product, pk=pk)

#     # Session-based cart example
#     cart = request.session.get('cart', {})
#     cart[str(product.id)] = cart.get(str(product.id), 0) + 1
#     request.session['cart'] = cart

#     return redirect('index')  # or 'products_index'

from django.shortcuts import render, get_object_or_404, redirect
from products.models import Product

def cart_detail(request):
    cart = request.session.get('cart', {})  # get the cart from session
    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, pk=product_id)
        item_total = product.price * quantity
        total += item_total
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'item_total': item_total
        })

    return render(request, 'cart_detail.html', {'cart_items': cart_items, 'total': total})

def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get('cart', {})
    cart[str(product.id)] = cart.get(str(product.id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart_detail')

def remove_from_cart(request, pk):
    cart = request.session.get('cart', {})
    if str(pk) in cart:
        del cart[str(pk)]
        request.session['cart'] = cart
    return redirect('cart_detail')

@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.warning(request, "Your cart is empty.")
        return redirect('cart_detail')

    total = 0
    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, pk=product_id)
        total += product.price * quantity

    if request.method == 'POST':
        # Create order
        order = Order.objects.create(user=request.user, total_amount=total)
        for product_id, quantity in cart.items():
            product = get_object_or_404(Product, pk=product_id)
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )
        # Clear the cart
        request.session['cart'] = {}
        messages.success(request, f"Order #{order.id} has been placed successfully!")
        return redirect('index')

    return render(request, 'checkout.html', {'total': total, 'cart': cart})

