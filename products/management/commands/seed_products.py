"""
Usage:  python manage.py seed_products
Seeds the database with 50 sample products across 5 categories.
"""
import random
from django.core.management.base import BaseCommand
from products.models import Category, Product

CATEGORIES = ["Electronics", "Clothing", "Books", "Home & Kitchen", "Sports"]

SAMPLE_PRODUCTS = [
    # Electronics
    ("Wireless Noise-Cancelling Headphones", "Electronics", 149.99,
     "Premium over-ear headphones with 30-hour battery life and ANC technology."),
    ("Mechanical Keyboard RGB", "Electronics", 89.99,
     "Compact TKL keyboard with Cherry MX switches and per-key RGB lighting."),
    ("4K Webcam 60fps", "Electronics", 119.99,
     "Ultra-sharp webcam with autofocus and built-in ring light for streaming."),
    ("Smart Watch Pro Max", "Electronics", 299.99,
     "Health monitoring smartwatch with GPS, SpO2, and 7-day battery."),
    ("Portable SSD 1TB", "Electronics", 79.99,
     "USB-C NVMe portable drive with 1050 MB/s read speed."),
    ("Bluetooth Speaker Waterproof", "Electronics", 59.99,
     "360° sound, IPX7 waterproof, 20-hour playback."),
    ("USB-C Hub 10-in-1", "Electronics", 49.99,
     "Supports 4K HDMI, 100W PD, SD card, Gigabit Ethernet."),
    ("LED Desk Lamp", "Electronics", 39.99,
     "Touch dimming, 3 colour modes, built-in USB charging port."),
    ("Ergonomic Mouse Wireless", "Electronics", 69.99,
     "Vertical ergonomic design, 4000 DPI, silent clicks."),
    ("Monitor 27-inch 144Hz", "Electronics", 329.99,
     "IPS panel, 1ms GTG, HDR400, FreeSync Premium."),

    # Clothing
    ("Merino Wool Sweater", "Clothing", 89.99,
     "100% premium merino wool, naturally odour-resistant, machine washable."),
    ("Running Shorts 2-in-1", "Clothing", 34.99,
     "Lightweight moisture-wicking fabric with inner compression liner."),
    ("Winter Puffer Jacket", "Clothing", 129.99,
     "600-fill-power down, water-resistant DWR coating, packable."),
    ("Yoga Leggings High-Waist", "Clothing", 54.99,
     "4-way stretch fabric, squat-proof, deep side pockets."),
    ("Linen Shirt Summer", "Clothing", 44.99,
     "Breathable 100% linen, relaxed fit, natural stone wash."),
    ("Denim Jacket Classic", "Clothing", 74.99,
     "Washed indigo denim, unisex fit, chest and side pockets."),
    ("Compression Socks (3-pack)", "Clothing", 24.99,
     "Graduated compression 15-20 mmHg, moisture-wicking."),
    ("Raincoat Packable", "Clothing", 99.99,
     "100% waterproof, taped seams, packs into its own pocket."),
    ("Thermal Base Layer Set", "Clothing", 64.99,
     "Top + bottom, 4.6 tog warmth rating, antimicrobial finish."),
    ("Casual Chinos Slim-Fit", "Clothing", 49.99,
     "Stretch cotton blend, 5-pocket design, wrinkle-resistant."),

    # Books
    ("Clean Code – Robert Martin", "Books", 39.99,
     "A handbook of agile software craftsmanship. Essential for developers."),
    ("Atomic Habits – James Clear", "Books", 17.99,
     "An easy and proven way to build good habits and break bad ones."),
    ("Dune – Frank Herbert", "Books", 14.99,
     "The epic science-fiction masterpiece. Winner of Hugo and Nebula awards."),
    ("Thinking Fast and Slow", "Books", 18.99,
     "Daniel Kahneman explores two systems that drive the way we think."),
    ("The Pragmatic Programmer", "Books", 44.99,
     "Your journey to mastery — David Thomas and Andrew Hunt."),
    ("Deep Work – Cal Newport", "Books", 16.99,
     "Rules for focused success in a distracted world."),
    ("Zero to One – Peter Thiel", "Books", 15.99,
     "Notes on startups, or how to build the future."),
    ("Educated – Tara Westover", "Books", 13.99,
     "A memoir about a young girl who leaves her survivalist family to find her own place."),
    ("Python Crash Course 3rd Ed", "Books", 35.99,
     "A hands-on, project-based introduction to Python programming."),
    ("Sapiens – Yuval Noah Harari", "Books", 19.99,
     "A brief history of humankind from the Stone Age to the 21st century."),

    # Home & Kitchen
    ("French Press Coffee Maker", "Home & Kitchen", 34.99,
     "34 oz borosilicate glass, double-wall insulated, 4-level filtration."),
    ("Air Purifier HEPA H13", "Home & Kitchen", 89.99,
     "Covers 500 sq ft, removes 99.97% of particles, ultra-quiet 24 dB."),
    ("Cast Iron Skillet 12-inch", "Home & Kitchen", 44.99,
     "Pre-seasoned, works on all hobs including induction, oven-safe to 500°F."),
    ("Bamboo Cutting Board Set", "Home & Kitchen", 29.99,
     "3 sizes with juice grooves, antimicrobial bamboo surface."),
    ("Instant Pot Duo 7-in-1", "Home & Kitchen", 99.99,
     "Electric pressure cooker, slow cooker, rice cooker, and more."),
    ("Stainless Steel Water Bottle 1L", "Home & Kitchen", 24.99,
     "Triple-wall insulation, keeps cold 48h / hot 24h, BPA-free."),
    ("Silicone Baking Mat Set", "Home & Kitchen", 19.99,
     "Non-stick, reusable, dishwasher-safe, replaces parchment paper."),
    ("Digital Kitchen Scale", "Home & Kitchen", 14.99,
     "0.1g precision, 5kg max, tare function, slim profile."),
    ("Sous Vide Precision Cooker", "Home & Kitchen", 79.99,
     "1200W, Wi-Fi enabled, ±0.1°C accuracy."),
    ("Ceramic Non-Stick Pan Set", "Home & Kitchen", 69.99,
     "PFOA-free ceramic coating, induction-ready, oven-safe 450°F."),

    # Sports
    ("Yoga Mat Non-Slip 6mm", "Sports", 39.99,
     "Extra-thick, alignment lines, carry strap included."),
    ("Adjustable Dumbbell Set", "Sports", 189.99,
     "5–52.5 lbs per dumbbell, quick-change dial, replaces 15 pairs."),
    ("Resistance Bands Set (5-pack)", "Sports", 24.99,
     "Natural latex, 10–50 lbs resistance, includes carry bag."),
    ("Foam Roller Deep Tissue", "Sports", 29.99,
     "High-density EVA foam, grid texture for targeted myofascial release."),
    ("Jump Rope Speed Cable", "Sports", 19.99,
     "Ball-bearing handles, adjustable cable, ideal for HIIT."),
    ("Gym Gloves Full-Finger", "Sports", 22.99,
     "Neoprene padding, wrist wrap support, anti-slip silicone."),
    ("Pull-Up Bar Doorframe", "Sports", 34.99,
     "No screws needed, multi-grip positions, supports up to 300 lbs."),
    ("Kettlebell Cast Iron 24kg", "Sports", 54.99,
     "Competition-style flat base, powder-coated for grip."),
    ("Running Hydration Vest", "Sports", 59.99,
     "2L bladder, bounce-free fit system, front bottle pockets."),
    ("Ab Roller with Knee Pad", "Sports", 16.99,
     "Dual wheel for stability, ergonomic handles, non-slip rubber."),
]


class Command(BaseCommand):
    help = "Seed the database with sample products"

    def handle(self, *args, **kwargs):
        # Create categories
        cat_objects = {}
        for name in CATEGORIES:
            obj, _ = Category.objects.get_or_create(name=name)
            cat_objects[name] = obj
        self.stdout.write(f"  ✔ {len(CATEGORIES)} categories ready")

        # Create products
        created = 0
        for name, cat_name, price, desc in SAMPLE_PRODUCTS:
            if not Product.objects.filter(name=name).exists():
                Product.objects.create(
                    name=name,
                    description=desc,
                    price=price,
                    category=cat_objects[cat_name],
                    stock=random.randint(5, 200),
                    rating=round(random.uniform(3.5, 5.0), 1),
                )
                created += 1

        self.stdout.write(self.style.SUCCESS(
            f"  ✔ {created} new products seeded ({len(SAMPLE_PRODUCTS) - created} already existed)"
        ))
