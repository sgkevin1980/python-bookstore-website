from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
import json
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

# Simple in-memory book storage (in real app, use database)
books = [
    {
        'id': 1,
        'title': 'The Great Gatsby',
        'author': 'F. Scott Fitzgerald',
        'price': 12.99,
        'description': 'A classic American novel set in the Jazz Age.',
        'stock': 10,
        'image': 'great-gatsby.jpg'
    },
    {
        'id': 2,
        'title': 'To Kill a Mockingbird',
        'author': 'Harper Lee',
        'price': 14.99,
        'description': 'A gripping tale of racial injustice and childhood innocence.',
        'stock': 8,
        'image': 'mockingbird.jpg'
    },
    {
        'id': 3,
        'title': '1984',
        'author': 'George Orwell',
        'price': 13.99,
        'description': 'A dystopian novel about totalitarian control.',
        'stock': 15,
        'image': '1984.jpg'
    },
    {
        'id': 4,
        'title': 'Pride and Prejudice',
        'author': 'Jane Austen',
        'price': 11.99,
        'description': 'A romantic novel about manners and marriage.',
        'stock': 12,
        'image': 'pride-prejudice.jpg'
    }
]

# Shopping cart (in real app, use sessions or database)
cart = []

@app.route('/')
def home():
    """Home page showing featured books"""
    featured_books = books[:3]  # Show first 3 books as featured
    return render_template('home.html', featured_books=featured_books)

@app.route('/books')
def book_list():
    """Display all available books"""
    return render_template('books.html', books=books)

@app.route('/book/<int:book_id>')
def book_detail(book_id):
    """Display details of a specific book"""
    book = next((book for book in books if book['id'] == book_id), None)
    if not book:
        flash('Book not found!', 'error')
        return redirect(url_for('book_list'))
    return render_template('book_detail.html', book=book)

@app.route('/add_to_cart/<int:book_id>', methods=['POST'])
def add_to_cart(book_id):
    """Add a book to the shopping cart"""
    book = next((book for book in books if book['id'] == book_id), None)
    if not book:
        flash('Book not found!', 'error')
        return redirect(url_for('book_list'))
    
    if book['stock'] > 0:
        cart.append(book.copy())
        book['stock'] -= 1
        flash(f'"{book["title"]}" added to cart!', 'success')
    else:
        flash('Sorry, this book is out of stock!', 'error')
    
    return redirect(url_for('book_detail', book_id=book_id))

@app.route('/cart')
def view_cart():
    """Display shopping cart"""
    total = sum(book['price'] for book in cart)
    return render_template('cart.html', cart=cart, total=total)

@app.route('/remove_from_cart/<int:index>')
def remove_from_cart(index):
    """Remove a book from the cart"""
    if 0 <= index < len(cart):
        removed_book = cart.pop(index)
        # Add back to stock
        for book in books:
            if book['id'] == removed_book['id']:
                book['stock'] += 1
                break
        flash(f'"{removed_book["title"]}" removed from cart!', 'info')
    return redirect(url_for('view_cart'))

@app.route('/search')
def search():
    """Search for books by title or author"""
    query = request.args.get('query', '').lower()
    if query:
        filtered_books = [
            book for book in books 
            if query in book['title'].lower() or query in book['author'].lower()
        ]
    else:
        filtered_books = []
    return render_template('search.html', books=filtered_books, query=query)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 