from flask import Flask
from extensions import db, login_manager
from config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    # Import blueprints INSIDE function to avoid circular imports
    from routes.main import main_bp
    from routes.auth import auth_bp
    from routes.books import books_bp
    from routes.cart import cart_bp
    from routes.admin import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(books_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')

    with app.app_context():
        db.create_all()
        seed_data()

    return app


def seed_data():
    """Add default admin and sample books if database is empty."""
    from models.user import User
    from models.book import Book, Category

    if not User.query.filter_by(email='admin@booknest.com').first():
        admin = User(username='admin', email='admin@booknest.com', role='admin')
        admin.set_password('Admin@12345')
        db.session.add(admin)
        db.session.commit()

    if not Category.query.first():
        cats = ['Fiction', 'Science', 'Technology', 'History', 'Self-Help']
        for c in cats:
            db.session.add(Category(name=c, slug=c.lower().replace(' ', '-')))
        db.session.commit()

        tech = Category.query.filter_by(name='Technology').first()
        fiction = Category.query.filter_by(name='Fiction').first()
        sample_books = [
            Book(title='Flask Web Development', author='Miguel Grinberg',
                 price=850, stock=10, category_id=tech.id,
                 description='Build web applications with Python and Flask.'),
            Book(title='Python Crash Course', author='Eric Matthes',
                 price=720, stock=15, category_id=tech.id,
                 description='A hands-on, project-based introduction to Python.'),
            Book(title='Clean Code', author='Robert C. Martin',
                 price=950, stock=8, category_id=tech.id,
                 description='A handbook of agile software craftsmanship.'),
            Book(title='The Alchemist', author='Paulo Coelho',
                 price=450, stock=20, category_id=fiction.id,
                 description='A magical story about following your dreams.'),
        ]
        for b in sample_books:
            db.session.add(b)
        db.session.commit()


app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
