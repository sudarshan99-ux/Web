from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models.book import Book, Category
from extensions import db
from functools import wraps

books_bp = Blueprint('books', __name__)


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated


@books_bp.route('/books')
def book_list():
    query = request.args.get('q', '').strip()
    category_id = request.args.get('category', type=int)
    books_query = Book.query
    if query:
        books_query = books_query.filter(
            (Book.title.ilike(f'%{query}%')) | (Book.author.ilike(f'%{query}%'))
        )
    if category_id:
        books_query = books_query.filter_by(category_id=category_id)
    books = books_query.order_by(Book.created_at.desc()).all()
    categories = Category.query.all()
    return render_template('books/list.html', books=books, categories=categories,
                           query=query, selected_category=category_id)


@books_bp.route('/books/<int:book_id>')
def book_detail(book_id):
    book = Book.query.get_or_404(book_id)
    related = Book.query.filter_by(category_id=book.category_id).filter(Book.id != book_id).limit(4).all()
    return render_template('books/detail.html', book=book, related=related)


@books_bp.route('/admin/books')
@login_required
@admin_required
def admin_books():
    books = Book.query.order_by(Book.created_at.desc()).all()
    return render_template('admin/books.html', books=books)


@books_bp.route('/admin/books/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_book():
    categories = Category.query.all()
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        price = request.form.get('price', 0)
        stock = request.form.get('stock', 0)
        description = request.form.get('description', '').strip()
        image_url = request.form.get('image_url', '').strip()
        category_id = request.form.get('category_id', type=int)
        if not title or not author or not price:
            flash('Title, author and price are required.', 'danger')
            return render_template('admin/add_edit_book.html', categories=categories, book=None)
        book = Book(title=title, author=author, price=float(price),
                    stock=int(stock), description=description,
                    image_url=image_url, category_id=category_id)
        db.session.add(book)
        db.session.commit()
        flash(f'Book "{title}" added successfully!', 'success')
        return redirect(url_for('books.admin_books'))
    return render_template('admin/add_edit_book.html', categories=categories, book=None)


@books_bp.route('/admin/books/edit/<int:book_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)
    categories = Category.query.all()
    if request.method == 'POST':
        book.title = request.form.get('title', book.title).strip()
        book.author = request.form.get('author', book.author).strip()
        book.price = float(request.form.get('price', book.price))
        book.stock = int(request.form.get('stock', book.stock))
        book.description = request.form.get('description', '').strip()
        book.image_url = request.form.get('image_url', '').strip()
        book.category_id = request.form.get('category_id', type=int)
        db.session.commit()
        flash('Book updated successfully!', 'success')
        return redirect(url_for('books.admin_books'))
    return render_template('admin/add_edit_book.html', categories=categories, book=book)


@books_bp.route('/admin/books/delete/<int:book_id>', methods=['POST'])
@login_required
@admin_required
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    flash(f'Book "{book.title}" deleted.', 'info')
    return redirect(url_for('books.admin_books'))
