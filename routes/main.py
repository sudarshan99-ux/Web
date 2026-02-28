from flask import Blueprint, render_template
from models.book import Book, Category

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    featured_books = Book.query.order_by(Book.created_at.desc()).limit(8).all()
    categories = Category.query.all()
    return render_template('home.html', books=featured_books, categories=categories)


@main_bp.route('/about')
def about():
    return render_template('about.html')


@main_bp.route('/contact')
def contact():
    return render_template('contact.html')
