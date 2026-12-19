from decimal import Decimal
from django.shortcuts import get_object_or_404, redirect, render
from .models import Order, OrderItem, Product


def product_list(request):
    products = Product.objects.all()
    cart = request.session.get("cart", {})
    cart_count = sum(cart.values())
    return render(
        request,
        "store/product_list.html",
        {"products": products, "cart_count": cart_count},
    )


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    cart = request.session.get("cart", {})
    cart_count = sum(cart.values())
    return render(
        request,
        "store/product_detail.html",
        {"product": product, "cart_count": cart_count},
    )


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get("cart", {})
    pid = str(product.id)
    current_qty = cart.get(pid, 0)

    if current_qty < product.stock:
        cart[pid] = current_qty + 1
        request.session["cart"] = cart

    return redirect("cart_detail")


def remove_from_cart(request, product_id):
    cart = request.session.get("cart", {})
    pid = str(product_id)
    if pid in cart:
        del cart[pid]
        request.session["cart"] = cart
    return redirect("cart_detail")


def cart_detail(request):
    cart = request.session.get("cart", {})
    items = []
    total = Decimal("0.00")

    for pid, qty in cart.items():
        product = Product.objects.filter(id=int(pid)).first()
        if product:
            subtotal = product.price * qty
            total += subtotal
            items.append(
                {"product": product, "quantity": qty, "subtotal": subtotal}
            )
    cart_count = sum(item["quantity"] for item in items)        
    context = {
        "cart_items": items,
        "total": total,
        "cart_count": cart_count,
    }
    return render(request, "store/cart.html", context)


def checkout(request):
    cart = request.session.get("cart", {})
    if not cart:
        return redirect("product_list")

    if request.method == "POST":
        order = Order.objects.create()
        for pid, qty in cart.items():
            product = Product.objects.filter(id=int(pid)).first()
            if product and product.stock >= qty:
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=qty,
                    price=product.price,
                )
                product.stock -= qty
                product.save()
        request.session["cart"] = {}
        return render(request, "store/order_success.html", {"order": order})

    items = []
    total = Decimal("0.00")
    for pid, qty in cart.items():
        product = Product.objects.filter(id=int(pid)).first()
        if product:
            subtotal = product.price * qty
            total += subtotal
            items.append(
                {"product": product, "quantity": qty, "subtotal": subtotal}
            )

    return render(
        request,
        "store/checkout.html",
        {"items": items, "total": total},
    )