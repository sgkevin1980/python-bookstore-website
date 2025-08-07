# 📚 BookStore Website

A simple and elegant online bookstore built with Python Flask. This project demonstrates modern web development practices with a clean, responsive design.

## ✨ Features

- **📖 Book Catalog**: Browse and search through a collection of books
- **🔍 Search Functionality**: Find books by title or author
- **🛒 Shopping Cart**: Add/remove books from your cart
- **📱 Responsive Design**: Works perfectly on desktop and mobile
- **🎨 Modern UI**: Clean, professional interface with Bootstrap 5
- **⚡ Fast & Lightweight**: Built with Flask for optimal performance

## 🛠️ Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Icons**: Font Awesome
- **Template Engine**: Jinja2

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd bookstore-website
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:5000`

## 🚀 Usage

### Home Page
- View featured books
- Navigate to different sections
- Quick access to search and cart

### Browse Books
- View all available books
- See book details, prices, and stock status
- Add books directly to cart

### Book Details
- View detailed information about any book
- Add to cart functionality
- Navigation breadcrumbs

### Shopping Cart
- Review selected books
- Remove items if needed
- View order summary with tax and shipping
- Proceed to checkout (demo functionality)

### Search
- Search by book title or author
- Highlighted search terms in results
- Helpful search tips for better results

## 📁 Project Structure

```
bookstore-website/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── home.html         # Home page
│   ├── books.html        # Books listing
│   ├── book_detail.html  # Book details
│   ├── cart.html         # Shopping cart
│   └── search.html       # Search page
└── static/              # Static files
    └── css/
        └── style.css    # Custom styles
```

## 🎯 Key Learning Points

This project demonstrates:

- **Flask Web Framework**: Routing, templates, and request handling
- **Template Inheritance**: Using Jinja2 for reusable templates
- **Responsive Design**: Mobile-first approach with Bootstrap
- **State Management**: Simple cart functionality
- **Search Implementation**: Text-based filtering
- **Modern CSS**: Gradients, animations, and hover effects

## 🔧 Customization

### Adding New Books
Edit the `books` list in `app.py`:

```python
books = [
    {
        'id': 5,
        'title': 'Your Book Title',
        'author': 'Author Name',
        'price': 15.99,
        'description': 'Book description...',
        'stock': 20,
        'image': 'book-image.jpg'
    }
]
```

### Styling Changes
Modify `static/css/style.css` to customize:
- Colors and themes
- Layout and spacing
- Animations and transitions
- Responsive breakpoints

### Adding New Features
Potential enhancements:
- User authentication
- Database integration
- Payment processing
- Admin panel
- Book reviews and ratings

## 🐛 Troubleshooting

### Common Issues

1. **Import Error**: Make sure you're in the virtual environment
   ```bash
   source venv/bin/activate
   ```

2. **Port Already in Use**: Change the port in `app.py`
   ```python
   app.run(debug=True, port=5001)
   ```

3. **Static Files Not Loading**: Ensure the `static` folder structure is correct

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📞 Support

If you have any questions or issues, please create an issue on GitHub.

---

**Happy Coding! 🚀** # python-bookstore-website
