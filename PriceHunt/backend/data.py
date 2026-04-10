# ============================================================
#   PriceHunt - Product Database
#   FILE    : data.py
#   PURPOSE : All product data stored here
#             Backend (app.py) imports this file
# ============================================================

PRODUCTS = [
    {
        "id": 1, "name": "iPhone 15 (128GB, Black)",
        "brand": "Apple", "category": "Smartphones", "emoji": "📱",
        "rating": 4.6, "reviews": 12400,
        "keywords": ["iphone", "iphone 15", "apple", "mobile", "phone", "iph"],
        "stores": {
            "Amazon": 79900, "Flipkart": 78999, "Meesho": None,
            "Myntra": None, "Croma": 79990, "Snapdeal": None,
            "Ajio": None, "Nykaa": None, "Local Store": 82000
        },
        "delivery": {"Amazon": "Get it Tomorrow", "Flipkart": "Free Delivery", "Croma": "Free Pickup", "Local Store": "Pick up today"}
    },
    {
        "id": 2, "name": "iPhone 14 (128GB, Midnight)",
        "brand": "Apple", "category": "Smartphones", "emoji": "📱",
        "rating": 4.5, "reviews": 18600,
        "keywords": ["iphone 14", "apple", "iphone", "mobile", "phone", "iph"],
        "stores": {
            "Amazon": 65999, "Flipkart": 63999, "Meesho": None,
            "Myntra": None, "Croma": 66990, "Snapdeal": 64500,
            "Ajio": None, "Nykaa": None, "Local Store": 68000
        },
        "delivery": {"Amazon": "Get it Tomorrow", "Flipkart": "Free Delivery", "Snapdeal": "5-7 days", "Local Store": "Pick up today"}
    },
    {
        "id": 3, "name": "Samsung Galaxy S23 (256GB)",
        "brand": "Samsung", "category": "Smartphones", "emoji": "📱",
        "rating": 4.4, "reviews": 9800,
        "keywords": ["samsung", "galaxy s23", "android", "smartphone", "sam"],
        "stores": {
            "Amazon": 62999, "Flipkart": 61490, "Meesho": None,
            "Myntra": None, "Croma": 64990, "Snapdeal": 63500,
            "Ajio": None, "Nykaa": None, "Local Store": 66000
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Croma": "Installation included"}
    },
    {
        "id": 4, "name": "Samsung Galaxy A54 5G (8GB/128GB)",
        "brand": "Samsung", "category": "Smartphones", "emoji": "📱",
        "rating": 4.2, "reviews": 14500,
        "keywords": ["samsung", "galaxy a54", "android", "mid range", "sam"],
        "stores": {
            "Amazon": 33999, "Flipkart": 32490, "Meesho": None,
            "Myntra": None, "Croma": 34990, "Snapdeal": 33000,
            "Ajio": None, "Nykaa": None, "Local Store": 35500
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery"}
    },
    {
        "id": 5, "name": "Redmi Note 13 Pro (8GB/256GB)",
        "brand": "Xiaomi", "category": "Smartphones", "emoji": "📱",
        "rating": 4.3, "reviews": 21000,
        "keywords": ["redmi", "redmi note 13", "xiaomi", "budget phone", "red"],
        "stores": {
            "Amazon": 24999, "Flipkart": 23999, "Meesho": 22500,
            "Myntra": None, "Croma": 25990, "Snapdeal": 24499,
            "Ajio": None, "Nykaa": None, "Local Store": 26000
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Meesho": "5-7 days"}
    },
    {
        "id": 6, "name": "boAt Airdopes 141 TWS Earbuds",
        "brand": "boAt", "category": "Audio", "emoji": "🎧",
        "rating": 4.1, "reviews": 55000,
        "keywords": ["boat", "earbuds", "tws", "wireless", "airdopes", "boa"],
        "stores": {
            "Amazon": 1299, "Flipkart": 999, "Meesho": 899,
            "Myntra": 1199, "Croma": 1499, "Snapdeal": 1099,
            "Ajio": None, "Nykaa": None, "Local Store": 1600
        },
        "delivery": {"Amazon": "Tomorrow", "Flipkart": "Free Delivery", "Meesho": "6-7 days", "Myntra": "3-5 days"}
    },
    {
        "id": 7, "name": "boAt Rockerz 450 Bluetooth Headphone",
        "brand": "boAt", "category": "Audio", "emoji": "🎧",
        "rating": 4.0, "reviews": 32000,
        "keywords": ["boat", "headphone", "rockerz", "bluetooth", "boa"],
        "stores": {
            "Amazon": 1299, "Flipkart": 1199, "Meesho": 1099,
            "Myntra": 1299, "Croma": 1499, "Snapdeal": 1249,
            "Ajio": None, "Nykaa": None, "Local Store": 1600
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Meesho": "5-7 days"}
    },
    {
        "id": 8, "name": "Sony WH-1000XM5 Headphones",
        "brand": "Sony", "category": "Audio", "emoji": "🎧",
        "rating": 4.7, "reviews": 8900,
        "keywords": ["sony", "headphones", "xm5", "anc", "noise cancelling", "son"],
        "stores": {
            "Amazon": 24990, "Flipkart": 23999, "Meesho": None,
            "Myntra": None, "Croma": 25990, "Snapdeal": 24500,
            "Ajio": None, "Nykaa": None, "Local Store": 27000
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Croma": "Free delivery"}
    },
    {
        "id": 9, "name": "Samsung 43 inch 4K Crystal UHD Smart TV",
        "brand": "Samsung", "category": "Televisions", "emoji": "📺",
        "rating": 4.4, "reviews": 14200,
        "keywords": ["samsung tv", "tv", "television", "4k", "smart tv", "sam", "tel"],
        "stores": {
            "Amazon": 32990, "Flipkart": 31490, "Meesho": None,
            "Myntra": None, "Croma": 34990, "Snapdeal": 33500,
            "Ajio": None, "Nykaa": None, "Local Store": 35000
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Croma": "Free installation", "Local Store": "Same day"}
    },
    {
        "id": 10, "name": "HP Laptop 15s (i5, 16GB, 512GB SSD)",
        "brand": "HP", "category": "Laptops", "emoji": "💻",
        "rating": 4.3, "reviews": 7600,
        "keywords": ["laptop", "hp", "hp laptop", "computer", "notebook", "lap"],
        "stores": {
            "Amazon": 54990, "Flipkart": 52990, "Meesho": None,
            "Myntra": None, "Croma": 55990, "Snapdeal": 53500,
            "Ajio": None, "Nykaa": None, "Local Store": 57000
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Croma": "Free setup"}
    },
    {
        "id": 11, "name": "Lenovo IdeaPad Slim 3 (Ryzen 5, 8GB)",
        "brand": "Lenovo", "category": "Laptops", "emoji": "💻",
        "rating": 4.2, "reviews": 5400,
        "keywords": ["lenovo", "ideapad", "lenovo laptop", "amd laptop", "lap", "len"],
        "stores": {
            "Amazon": 41990, "Flipkart": 39990, "Meesho": None,
            "Myntra": None, "Croma": 43990, "Snapdeal": 41000,
            "Ajio": None, "Nykaa": None, "Local Store": 44000
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery"}
    },
    {
        "id": 12, "name": "Nike Air Max 270 (UK 8)",
        "brand": "Nike", "category": "Footwear", "emoji": "👟",
        "rating": 4.5, "reviews": 18700,
        "keywords": ["nike", "air max", "sneakers", "sports shoes", "footwear", "nik"],
        "stores": {
            "Amazon": 10995, "Flipkart": 9999, "Meesho": 8500,
            "Myntra": 10499, "Croma": None, "Snapdeal": 9499,
            "Ajio": 10199, "Nykaa": None, "Local Store": 11500
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Myntra": "4-5 days", "Ajio": "3-5 days"}
    },
    {
        "id": 13, "name": "Nike Revolution 6 Running Shoes",
        "brand": "Nike", "category": "Footwear", "emoji": "👟",
        "rating": 4.3, "reviews": 11200,
        "keywords": ["nike", "revolution", "running shoes", "nik"],
        "stores": {
            "Amazon": 4595, "Flipkart": 3999, "Meesho": 3599,
            "Myntra": 4495, "Croma": None, "Snapdeal": 3899,
            "Ajio": 4199, "Nykaa": None, "Local Store": 4800
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Myntra": "4-5 days"}
    },
    {
        "id": 14, "name": "Adidas Ultraboost 22 (UK 9)",
        "brand": "Adidas", "category": "Footwear", "emoji": "👟",
        "rating": 4.4, "reviews": 9200,
        "keywords": ["adidas", "ultraboost", "adidas shoes", "running", "sneakers", "adi"],
        "stores": {
            "Amazon": 12999, "Flipkart": 11999, "Meesho": None,
            "Myntra": 12499, "Croma": None, "Snapdeal": 12199,
            "Ajio": 11799, "Nykaa": None, "Local Store": 13500
        },
        "delivery": {"Amazon": "Free Delivery", "Myntra": "3-5 days", "Ajio": "3-4 days"}
    },
    {
        "id": 15, "name": "Libas Women Anarkali Kurta Set",
        "brand": "Libas", "category": "Women's Fashion", "emoji": "👗",
        "rating": 4.3, "reviews": 6700,
        "keywords": ["kurta", "anarkali", "women kurta", "libas", "ethnic", "kur"],
        "stores": {
            "Amazon": 1299, "Flipkart": None, "Meesho": 899,
            "Myntra": 1199, "Croma": None, "Snapdeal": 1099,
            "Ajio": 1149, "Nykaa": None, "Local Store": 1500
        },
        "delivery": {"Amazon": "Free Delivery", "Meesho": "5-7 days", "Myntra": "4-5 days", "Ajio": "3-5 days"}
    },
    {
        "id": 16, "name": "Levi's 511 Slim Fit Jeans (32x30)",
        "brand": "Levi's", "category": "Men's Fashion", "emoji": "👖",
        "rating": 4.5, "reviews": 22000,
        "keywords": ["levis", "jeans", "slim jeans", "denim", "men fashion", "jea", "lev"],
        "stores": {
            "Amazon": 3499, "Flipkart": 3199, "Meesho": 2799,
            "Myntra": 3499, "Croma": None, "Snapdeal": 3099,
            "Ajio": 3299, "Nykaa": None, "Local Store": 3800
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Meesho": "5-7 days", "Myntra": "3-5 days"}
    },
    {
        "id": 17, "name": "Maybelline SuperStay Matte Lipstick",
        "brand": "Maybelline", "category": "Beauty", "emoji": "💄",
        "rating": 4.2, "reviews": 34000,
        "keywords": ["lipstick", "maybelline", "makeup", "beauty", "lip", "may"],
        "stores": {
            "Amazon": 349, "Flipkart": 299, "Meesho": 249,
            "Myntra": 329, "Croma": None, "Snapdeal": 319,
            "Ajio": None, "Nykaa": 289, "Local Store": 380
        },
        "delivery": {"Amazon": "Tomorrow", "Flipkart": "Free Delivery", "Meesho": "6-7 days", "Nykaa": "3-5 days"}
    },
    {
        "id": 18, "name": "Lakme 9-to-5 Weightless Foundation",
        "brand": "Lakme", "category": "Beauty", "emoji": "💄",
        "rating": 4.0, "reviews": 19500,
        "keywords": ["foundation", "lakme", "makeup", "beauty", "face makeup", "lak"],
        "stores": {
            "Amazon": 499, "Flipkart": 449, "Meesho": 399,
            "Myntra": 479, "Croma": None, "Snapdeal": 459,
            "Ajio": None, "Nykaa": 429, "Local Store": 520
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Nykaa": "3-4 days"}
    },
    {
        "id": 19, "name": "Bajaj Mixer Grinder 500W (3 Jars)",
        "brand": "Bajaj", "category": "Kitchen", "emoji": "🥣",
        "rating": 4.2, "reviews": 28000,
        "keywords": ["mixer", "grinder", "mixer grinder", "bajaj", "kitchen", "mix"],
        "stores": {
            "Amazon": 1799, "Flipkart": 1649, "Meesho": 1550,
            "Myntra": None, "Croma": 1999, "Snapdeal": 1699,
            "Ajio": None, "Nykaa": None, "Local Store": 2100
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Croma": "Free delivery"}
    },
    {
        "id": 20, "name": "Titan Neo Analog Watch for Men",
        "brand": "Titan", "category": "Watches", "emoji": "⌚",
        "rating": 4.4, "reviews": 11200,
        "keywords": ["watch", "titan", "titan watch", "men watch", "analog", "wat", "tit"],
        "stores": {
            "Amazon": 2999, "Flipkart": 2799, "Meesho": 2599,
            "Myntra": 2999, "Croma": None, "Snapdeal": 2849,
            "Ajio": 2899, "Nykaa": None, "Local Store": 3200
        },
        "delivery": {"Amazon": "Free Delivery", "Flipkart": "Free Delivery", "Meesho": "5-7 days"}
    },
]
