# Web Dev Basics - Practice Scripts

## What This File Contains
Ready-to-use HTML and CSS code templates. Copy, save as `.html`, and open in browser.

---

## Template 1: Basic Page Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Business Name</title>
    <style>
        /* Your CSS goes here */
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 20px;
        }
    </style>
</head>
<body>
    <!-- Your content goes here -->
    <h1>Welcome to My Business</h1>
    <p>This is a paragraph of text.</p>
</body>
</html>
```

**Business Analogy**: This is like a business letter template - it has the header (letterhead), body (content), and proper formatting.

---

## Template 2: Business Card Style

```html
<!DOCTYPE html>
<html>
<head>
    <title>Contact Card</title>
    <style>
        .card {
            width: 350px;
            border: 1px solid #ddd;
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            font-family: Arial;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        .card h2 {
            color: #2c3e50;
            margin-bottom: 5px;
        }
        .card .title {
            color: #7f8c8d;
            font-size: 14px;
        }
        .card .contact {
            margin-top: 15px;
            font-size: 14px;
        }
        .card .email {
            color: #3498db;
        }
    </style>
</head>
<body>
    <div class="card">
        <h2>Ahmed Khan</h2>
        <p class="title">Marketing Manager</p>
        <hr>
        <div class="contact">
            <p>ABC Company Ltd.</p>
            <p class="email">ahmed@company.com</p>
            <p>+92 300 1234567</p>
        </div>
    </div>
</body>
</html>
```

---

## Template 3: Product Showcase

```html
<!DOCTYPE html>
<html>
<head>
    <title>Product Display</title>
    <style>
        body {
            font-family: Arial;
            background: #f5f5f5;
            padding: 20px;
        }
        .product-grid {
            display: flex;
            gap: 20px;
            flex-wrap: wrap;
        }
        .product {
            background: white;
            border-radius: 10px;
            padding: 15px;
            width: 200px;
            text-align: center;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        .product img {
            width: 150px;
            height: 150px;
            object-fit: cover;
            border-radius: 5px;
            background: #eee;
        }
        .product h3 {
            color: #2c3e50;
            margin: 10px 0 5px;
        }
        .product .price {
            color: #27ae60;
            font-size: 20px;
            font-weight: bold;
        }
        .product button {
            background: #3498db;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 5px;
            cursor: pointer;
            margin-top: 10px;
        }
        .product button:hover {
            background: #2980b9;
        }
    </style>
</head>
<body>
    <h1>Our Products</h1>
    <div class="product-grid">
        <div class="product">
            <div class="img-placeholder" style="width:150px;height:150px;background:#ddd;margin:0 auto;border-radius:5px;"></div>
            <h3>Laptop Pro</h3>
            <p class="price">$999</p>
            <button>Add to Cart</button>
        </div>
        <div class="product">
            <div class="img-placeholder" style="width:150px;height:150px;background:#ddd;margin:0 auto;border-radius:5px;"></div>
            <h3>Smart Phone</h3>
            <p class="price">$599</p>
            <button>Add to Cart</button>
        </div>
        <div class="product">
            <div class="img-placeholder" style="width:150px;height:150px;background:#ddd;margin:0 auto;border-radius:5px;"></div>
            <h3>Tablet Plus</h3>
            <p class="price">$449</p>
            <button>Add to Cart</button>
        </div>
    </div>
</body>
</html>
```

---

## Template 4: Contact Form

```html
<!DOCTYPE html>
<html>
<head>
    <title>Contact Us</title>
    <style>
        body {
            font-family: Arial;
            background: #f0f0f0;
            padding: 20px;
        }
        .form-container {
            background: white;
            max-width: 400px;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .form-container h2 {
            color: #2c3e50;
            margin-bottom: 20px;
        }
        .form-group {
            margin-bottom: 15px;
        }
        .form-group label {
            display: block;
            margin-bottom: 5px;
            color: #555;
        }
        .form-group input,
        .form-group textarea {
            width: 100%;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 5px;
            box-sizing: border-box;
        }
        .form-group textarea {
            height: 100px;
            resize: vertical;
        }
        .submit-btn {
            background: #27ae60;
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
        }
        .submit-btn:hover {
            background: #219a52;
        }
    </style>
</head>
<body>
    <div class="form-container">
        <h2>Contact Us</h2>
        <form>
            <div class="form-group">
                <label>Your Name</label>
                <input type="text" placeholder="Enter your name">
            </div>
            <div class="form-group">
                <label>Email Address</label>
                <input type="email" placeholder="Enter your email">
            </div>
            <div class="form-group">
                <label>Message</label>
                <textarea placeholder="How can we help you?"></textarea>
            </div>
            <button type="submit" class="submit-btn">Send Message</button>
        </form>
    </div>
</body>
</html>
```

---

## Template 5: Business Landing Page (Complete)

```html
<!DOCTYPE html>
<html>
<head>
    <title>My Business - Home</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: Arial, sans-serif;
        }

        /* Header */
        .header {
            background: #2c3e50;
            color: white;
            padding: 15px 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .header .logo {
            font-size: 24px;
            font-weight: bold;
        }
        .header nav a {
            color: white;
            text-decoration: none;
            margin-left: 20px;
        }

        /* Hero Section */
        .hero {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            text-align: center;
            padding: 80px 20px;
        }
        .hero h1 {
            font-size: 48px;
            margin-bottom: 20px;
        }
        .hero p {
            font-size: 20px;
            margin-bottom: 30px;
        }
        .hero .cta-button {
            background: #f39c12;
            color: white;
            padding: 15px 40px;
            border: none;
            border-radius: 5px;
            font-size: 18px;
            cursor: pointer;
        }

        /* Features Section */
        .features {
            padding: 60px 30px;
            background: #f9f9f9;
        }
        .features h2 {
            text-align: center;
            margin-bottom: 40px;
            color: #2c3e50;
        }
        .features-grid {
            display: flex;
            justify-content: center;
            gap: 30px;
            flex-wrap: wrap;
        }
        .feature-box {
            background: white;
            padding: 30px;
            border-radius: 10px;
            width: 280px;
            text-align: center;
            box-shadow: 0 3px 10px rgba(0,0,0,0.1);
        }
        .feature-box h3 {
            color: #667eea;
            margin-bottom: 10px;
        }

        /* Footer */
        .footer {
            background: #2c3e50;
            color: white;
            text-align: center;
            padding: 30px;
        }
    </style>
</head>
<body>
    <!-- Header -->
    <header class="header">
        <div class="logo">MyBusiness</div>
        <nav>
            <a href="#">Home</a>
            <a href="#">Services</a>
            <a href="#">About</a>
            <a href="#">Contact</a>
        </nav>
    </header>

    <!-- Hero Section -->
    <section class="hero">
        <h1>Grow Your Business Today</h1>
        <p>We provide solutions that help your business succeed</p>
        <button class="cta-button">Get Started</button>
    </section>

    <!-- Features Section -->
    <section class="features">
        <h2>Why Choose Us</h2>
        <div class="features-grid">
            <div class="feature-box">
                <h3>Quality Service</h3>
                <p>We deliver high-quality solutions that exceed expectations.</p>
            </div>
            <div class="feature-box">
                <h3>Expert Team</h3>
                <p>Our team has years of industry experience.</p>
            </div>
            <div class="feature-box">
                <h3>24/7 Support</h3>
                <p>We're always here to help whenever you need us.</p>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <p>&copy; 2024 MyBusiness. All rights reserved.</p>
        <p>Email: contact@mybusiness.com | Phone: +92 300 1234567</p>
    </footer>
</body>
</html>
```

---

## CSS Snippets - Copy & Use

### Centered Box
```css
.centered {
    display: flex;
    justify-content: center;
    align-items: center;
}
```

### Hover Effect Button
```css
.button {
    background: #3498db;
    color: white;
    padding: 10px 20px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    transition: background 0.3s;
}
.button:hover {
    background: #2980b9;
}
```

### Card Shadow
```css
.card {
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    border-radius: 10px;
    padding: 20px;
}
```

### Gradient Background
```css
.gradient {
    background: linear-gradient(135deg, #667eea, #764ba2);
}
```

---

## Practice Exercises

1. **Modify colors**: Change the blue (#3498db) to your brand color
2. **Add more products**: Copy a product div and change details
3. **Change fonts**: Try 'Georgia', 'Verdana', or Google Fonts
4. **Add images**: Replace placeholder divs with `<img src="...">` tags
5. **Make it yours**: Add your business name, tagline, and services
