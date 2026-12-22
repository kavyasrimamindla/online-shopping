
# Online Shopping Application

# About the project

A full-stack e-commerce web application built using Django.
It allows users to register, log in, browse products, manage
shopping carts, place orders and generate bills.

## Technologies Used
- Python
- Django
- Django REST Framework
- MySQL
- HTML
- CSS
- JavaScript
- Git and GitHub

## Features
- User registration, login and logout
- Product listing and category management
- Product details and images
- Add products to shopping cart
- Increment and decrement product quantity
- Checkout and order management
- Automatic bill generation
- REST API endpoints for product management

## Project Modules
- accounts: User authentication
- products: Product and category management
- cart: Shopping cart and quantity management
- orders: Checkout and bill generation

## Installation and Setup

1. Clone the repository:
   git clone https://github.com/kavyasrimamindla/online-shopping.git

2. Navigate to the project folder:
   cd online-shopping

3. Install dependencies:
   pip install -r requirements.txt

4. Create a MySQL database and configure the database
   settings in settings.py.

5. Create a .env file with:
   SECRET_KEY=your_django_secret_key
   DB_PASSWORD=your_mysql_password

6. Apply migrations:
   python manage.py migrate

7. Create a superuser:
   python manage.py createsuperuser

8. Run the server:
   python manage.py runserver

9. Open http://127.0.0.1:8000/ in your browser.

## Future Enhancements
- Online payment gateway integration
- Order tracking
- Product search and filtering
- Improved responsive design


## Application Screenshots

### Login Page
![Login](screenshots/login.png)

### Registration Page
![Registration](screenshots/register.png)

### Products Page
![Products](screenshots/home.png)

### Shopping Cart
![Cart](screenshots/cart.png)

### Bill Generation
![Bill](screenshots/bill.png)


## Author
Kavyasri Mamindla

