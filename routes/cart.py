from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import login_required, current_user
from models.book import Book
from models.order import Order, OrderItem
from extensions import db

cart_bp = Blueprint('cart', __name__)


def get_cart():
    return session.get('cart', {})


def save_cart(cart):
    session['cart'] = cart
    session.modified = True


@cart_bp.route('/cart')
def view_cart():
    cart = get_cart()
    items = []
    total = 0
    for book_id, qty in cart.items():
        book = Book.query.get(int(book_id))
        if book:
            subtotal = book.price * qty
            total += subtotal
            items.append({'book': book, 'qty': qty, 'subtotal': subtotal})
    return render_template('cart/cart.html', items=items, total=total)


@cart_bp.route('/cart/add/<int:book_id>', methods=['POST'])
def add_to_cart(book_id):
    book = Book.query.get_or_404(book_id)
    qty = int(request.form.get('qty', 1))
    cart = get_cart()
    key = str(book_id)
    cart[key] = cart.get(key, 0) + qty
    save_cart(cart)
    flash(f'"{book.title}" added to cart!', 'success')
    return redirect(request.referrer or url_for('books.book_list'))


@cart_bp.route('/cart/remove/<int:book_id>', methods=['POST'])
def remove_from_cart(book_id):
    cart = get_cart()
    cart.pop(str(book_id), None)
    save_cart(cart)
    flash('Item removed from cart.', 'info')
    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/cart/update', methods=['POST'])
def update_cart():
    cart = get_cart()
    for key in list(cart.keys()):
        new_qty = request.form.get(f'qty_{key}', type=int)
        if new_qty and new_qty > 0:
            cart[key] = new_qty
        elif new_qty == 0:
            cart.pop(key, None)
    save_cart(cart)
    flash('Cart updated.', 'success')
    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    cart = get_cart()
    if not cart:
        flash('Your cart is empty.', 'warning')
        return redirect(url_for('cart.view_cart'))
    items = []
    total = 0
    for book_id, qty in cart.items():
        book = Book.query.get(int(book_id))
        if book:
            subtotal = book.price * qty
            total += subtotal
            items.append({'book': book, 'qty': qty, 'subtotal': subtotal})
    if request.method == 'POST':
        address = request.form.get('address', '').strip()
        if not address:
            flash('Shipping address is required.', 'danger')
            return render_template('cart/checkout.html', items=items, total=total)
        order = Order(user_id=current_user.id, total_amount=total, shipping_address=address)
        db.session.add(order)
        db.session.flush()
        for item in items:
            oi = OrderItem(order_id=order.id, book_id=item['book'].id,
                           quantity=item['qty'], price_at_purchase=item['book'].price)
            db.session.add(oi)
        db.session.commit()
        save_cart({})
        flash(f'Order #{order.id} placed successfully!', 'success')
        return redirect(url_for('cart.order_detail', order_id=order.id))
    return render_template('cart/checkout.html', items=items, total=total)


@cart_bp.route('/orders')
@login_required
def my_orders():
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template('user/orders.html', orders=orders)


@cart_bp.route('/orders/<int:order_id>')
@login_required
def order_detail(order_id):
    order = Order.query.get_or_404(order_id)
    if order.user_id != current_user.id and current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('main.index'))
    return render_template('user/order_detail.html', order=order)
