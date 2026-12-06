
from django.shortcuts import render

def home(request):
    return render(request, 'restaurant/home.html')


def menu(request):
    foods = [
        {'name': 'Chicken Burger', 'price': 120, 'image': 'https://images.unsplash.com/photo-1571091718767-18b5b1457add?w=500'},
        {'name': 'Pizza', 'price': 250, 'image': 'https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500'},
        {'name': 'Noodles', 'price': 150, 'image': 'https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=500'},
        {'name': 'Chicken Biryani', 'price': 200, 'image': 'https://images.unsplash.com/photo-1563379091339-03246963d96c?w=500'},
        {'name': 'Fresh Salad', 'price': 100, 'image': 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=500'},
        {'name': 'Cheese Pizza', 'price': 280, 'image': 'https://images.unsplash.com/photo-1571407970349-bc81e7e96d47?w=500'},
        {'name': 'Cheese Burger', 'price': 160, 'image': 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500'},
        {'name': 'Pasta', 'price': 180, 'image': 'https://images.unsplash.com/photo-1473093295043-cdd812d0e601?w=500'},
        {'name': 'French Fries', 'price': 90, 'image': 'https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=500'},
        {'name': 'Pancakes', 'price': 130, 'image': 'https://images.unsplash.com/photo-1528207776546-365bb710ee93?w=500'},
        {'name': 'Doughnut', 'price': 70, 'image': 'https://images.unsplash.com/photo-1551024506-0bccd828d307?w=500'},
        {'name': 'Ice Cream', 'price': 80, 'image': 'https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=500'},
    ]

    return render(request, 'restaurant/menu.html', {'foods': foods})


def administration(request):
    people = [
        {'name': 'Arun Kumar', 'role': 'Restaurant Manager', 'photo': 'https://randomuser.me/api/portraits/men/32.jpg'},
        {'name': 'Priya', 'role': 'Head Chef', 'photo': 'https://randomuser.me/api/portraits/women/44.jpg'},
        {'name': 'Rahul', 'role': 'Assistant Manager', 'photo': 'https://randomuser.me/api/portraits/men/45.jpg'},
        {'name': 'Divya', 'role': 'HR Manager', 'photo': 'https://randomuser.me/api/portraits/women/68.jpg'},
        {'name': 'Vijay', 'role': 'Kitchen Supervisor', 'photo': 'https://randomuser.me/api/portraits/men/52.jpg'},
        {'name': 'Anitha', 'role': 'Customer Service Manager', 'photo': 'https://randomuser.me/api/portraits/women/50.jpg'},
    ]

    return render(request, 'restaurant/administration.html', {'people': people})


def contact(request):
    return render(request, 'restaurant/contact.html')
