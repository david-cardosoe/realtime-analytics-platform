
import random

products = [
        {"product_id": "X4K8P2Q9", "name": "Gaming Laptop", "category": "Computers", "price": 1499.99},
        {"product_id": "M7T3L9W1", "name": "Ultrabook Laptop", "category": "Computers", "price": 1299.99},
        {"product_id": "Z2F6R8D4", "name": "Desktop PC", "category": "Computers", "price": 999.99},
        {"product_id": "Q9B5H1N7", "name": "Mini PC", "category": "Computers", "price": 549.99},
        {"product_id": "L6W3C8Y2", "name": "All-in-One Computer", "category": "Computers", "price": 1199.99},

        {"product_id": "P4D9K7M1", "name": "Wireless Mouse", "category": "Accessories", "price": 29.99},
        {"product_id": "A1X6J8Q5", "name": "Mechanical Keyboard", "category": "Accessories", "price": 119.99},
        {"product_id": "T3R7B2L9", "name": "USB-C Hub", "category": "Accessories", "price": 49.99},
        {"product_id": "Y8M2F4N6", "name": "Laptop Sleeve", "category": "Accessories", "price": 24.99},
        {"product_id": "C5W1P9H3", "name": "Webcam HD", "category": "Accessories", "price": 69.99},

        {"product_id": "J2N7D5Z8", "name": "Smartphone", "category": "Mobile Devices", "price": 899.99},
        {"product_id": "R4F8T6K3", "name": "Tablet", "category": "Mobile Devices", "price": 499.99},
        {"product_id": "U6L9X1Q7", "name": "Smartwatch", "category": "Mobile Devices", "price": 299.99},
        {"product_id": "B3H5C2M4", "name": "Fitness Tracker", "category": "Mobile Devices", "price": 149.99},
        {"product_id": "G9V4P6Y1", "name": "Foldable Phone", "category": "Mobile Devices", "price": 1399.99},

        {"product_id": "K8Q1R3D5", "name": "Bluetooth Speaker", "category": "Audio", "price": 79.99},
        {"product_id": "H6Y4N7W2", "name": "Noise Cancelling Headphones", "category": "Audio", "price": 249.99},
        {"product_id": "S9F3T8M6", "name": "Wireless Earbuds", "category": "Audio", "price": 129.99},
        {"product_id": "D1C7X5L9", "name": "Studio Microphone", "category": "Audio", "price": 199.99},
        {"product_id": "V4J2K6P8", "name": "Soundbar", "category": "Audio", "price": 299.99},

        {"product_id": "E7R5B9Q1", "name": "4K Monitor", "category": "Displays", "price": 399.99},
        {"product_id": "F2N8T4D6", "name": "Ultrawide Monitor", "category": "Displays", "price": 499.99},
        {"product_id": "W6K3C1Z7", "name": "Portable Monitor", "category": "Displays", "price": 229.99},
        {"product_id": "O9H4L2M8", "name": "Gaming Monitor", "category": "Displays", "price": 349.99},
        {"product_id": "I3P7Y5X4", "name": "Touchscreen Monitor", "category": "Displays", "price": 459.99}
]


def get_random_product():
    random_product = random.choice(products)
    return random_product