# Ex.05 Complex Problem: Restaurant Website
## Date:

## AIM:
To develop a static Restaurant website to display the food items and services provided by them.

## DESIGN STEPS:

### Step 1:
Requirement collection.

### Step 2:
Creating the layout using HTML and CSS.

### Step 3:
Updating the sample content.

### Step 4:
Choose the appropriate style and color scheme.

### Step 5:
Validate the layout in various browsers.

### Step 6:
Validate the HTML code.

### Step 7:
Publish the website in Localhost.

## PROGRAM:
```

{% extends 'restaurant/base.html' %}

{% block content %}

<section>
    <h2>Our Administration Team</h2>

    <div class="admin-container">

        {% for person in people %}

        <div class="admin">
            <img src="{{ person.photo }}" alt="{{ person.name }}">
            <h3>{{ person.name }}</h3>
            <p>{{ person.role }}</p>
        </div>

        {% endfor %}

    </div>
</section>

{% endblock %}

```
```
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Foodie's Hub</title>
    <style>
        :root { color-scheme: light; font-family: Arial, sans-serif; color: #29231f; background: #fffaf3; }
        * { box-sizing: border-box; }
        body { margin: 0; }
        header { background: #7b2d20; color: white; padding: 1rem max(1.25rem, calc((100% - 1100px) / 2)); }
        header a { color: white; text-decoration: none; }
        .brand { font-size: 1.35rem; font-weight: 700; }
        nav { display: flex; flex-wrap: wrap; gap: 1.25rem; margin-top: .8rem; }
        main { max-width: 1100px; min-height: 75vh; margin: 0 auto; padding: 2rem 1.25rem; }
        .banner { padding: 3rem 1.5rem; border-radius: 1rem; color: white; text-align: center; background: #a94f31; }
        section { margin: 2rem 0; }
        .food-container, .admin-container { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 1rem; }
        .food, .admin, .contact-info { padding: 1rem; border-radius: .75rem; background: white; box-shadow: 0 2px 12px #4a281410; }
        .food img, .admin img { width: 100%; height: 180px; object-fit: cover; border-radius: .5rem; }
        footer { padding: 1.25rem; text-align: center; background: #f2e5d5; }
    </style>
</head>
<body>
    <header>
        <a class="brand" href="{% url 'home' %}">Foodie's Hub</a>
        <nav aria-label="Main navigation">
            <a href="{% url 'home' %}">Home</a>
            <a href="{% url 'menu' %}">Menu</a>
            <a href="{% url 'administration' %}">Our Team</a>
            <a href="{% url 'contact' %}">Contact</a>
        </nav>
    </header>
    <main>{% block content %}{% endblock %}</main>
    <footer>Foodie's Hub · Fresh food, made with care</footer>
</body>
</html>

```
```

{% extends 'restaurant/base.html' %}

{% block content %}

<section>
    <h2>Contact Us</h2>

    <div class="contact-info">

        <p><b>Restaurant:</b> Foodie's Hub</p>

        <p><b>Address:</b>
        Anna Nagar, Chennai, Tamil Nadu</p>

        <p><b>Phone:</b> +91 98765 43210</p>

        <p><b>Email:</b> foodieshub@gmail.com</p>

        <p><b>Opening Hours:</b> 10 AM - 10 PM</p>

    </div>
</section>

{% endblock %}

```
```

{% extends 'restaurant/base.html' %}

{% block content %}

<div class="banner">
    <h1>Welcome to Foodie's Hub</h1>
    <p>Experience the Taste of Happiness</p>
</div>

<section>
    <h2>About Our Restaurant</h2>
    <p>
        Welcome to Foodie's Hub! We serve delicious
        and freshly prepared food using quality ingredients.
        Enjoy tasty meals with your family and friends.
    </p>
</section>

<section>
    <h2>Why Choose Us?</h2>
    <p>Fresh Food | Best Quality | Affordable Prices</p>
</section>

{% endblock %}

```
```

{% extends 'restaurant/base.html' %}

{% block content %}

<section>
    <h2>Our Delicious Food Menu</h2>

    <div class="food-container">

        {% for food in foods %}

        <div class="food">
            <img src="{{ food.image }}" alt="{{ food.name }}">
            <h3>{{ food.name }}</h3>
            <p>₹{{ food.price }}</p>
        </div>

        {% endfor %}

    </div>
</section>

{% endblock %}

```
## OUTPUT:



## RESULT:
The program for designing static Restaurant website using HTML and CSS is completed successfully.
