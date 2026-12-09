from datetime import datetime, timezone
from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# Use "mongodb://localhost:27017/" for local MongoDB, or paste your MongoDB Atlas URI
MONGO_URI = "mongodb://localhost:27017/"
client = MongoClient(MONGO_URI)

# Automatically creates database 'happypaws_db' and collection 'bookings' on first insert
db = client["happypaws_db"]
bookings_collection = db["bookings"]

SERVICES = [
    {
        "title": "Daily Dog Walking",
        "price": "$25 / walk",
        "duration": "45 mins",
        "description": "Energetic neighborhood or park walks tailored to your dog's pace, complete with GPS route tracking and fresh water.",
        "image": "https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=700&q=80"
    },
    {
        "title": "Full-Day Doggie Daycare",
        "price": "$45 / day",
        "duration": "8 hours",
        "description": "Supervised group play in climate-controlled indoor and outdoor play yards with nap breaks and midday treats.",
        "image": "https://images.unsplash.com/photo-1587300003388-59208cc962cb?auto=format&fit=crop&w=700&q=80"
    },
    {
        "title": "Spa & Full Grooming",
        "price": "$65 / session",
        "duration": "2 hours",
        "description": "Organic oatmeal bath, gentle blow-dry, breed-specific haircut, nail trimming, and ear cleaning.",
        "image": "https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=700&q=80"
    },
    {
        "title": "Cozy Overnight Boarding",
        "price": "$70 / night",
        "duration": "24/7 Care",
        "description": "Private luxury suites with orthopedic bedding, bedtime stories, and round-the-clock staff supervision.",
        "image": "https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=700&q=80"
    }
]

GALLERY_PHOTOS = [
    {
        "name": "Buddy",
        "breed": "Golden Retriever",
        "caption": "Morning park fetch session",
        "image": "https://images.unsplash.com/photo-1552053831-71594a27632d?auto=format&fit=crop&w=700&q=80"
    },
    {
        "name": "Bella & Max",
        "breed": "Beagle & Mix",
        "caption": "Best friends in the daycare yard",
        "image": "https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=700&q=80"
    },
    {
        "name": "Charlie",
        "breed": "French Bulldog",
        "caption": "Post-spa nap time",
        "image": "https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=700&q=80"
    },
    {
        "name": "Milo",
        "breed": "Pembroke Corgi",
        "caption": "Ready for puppy obedience class",
        "image": "https://images.unsplash.com/photo-1537151608828-ea2b11777ee8?auto=format&fit=crop&w=700&q=80"
    }
]

@app.route("/")
def home():
    return render_template("home.html", featured_services=SERVICES[:3])

@app.route("/services")
def services():
    return render_template("services.html", services=SERVICES)

@app.route("/gallery")
def gallery():
    return render_template("gallery.html", photos=GALLERY_PHOTOS)

@app.route("/book", methods=["GET", "POST"])
def book():
    confirmation = None
    if request.method == "POST":
        new_booking = {
            "owner_name": request.form.get("owner_name"),
            "dog_name": request.form.get("dog_name"),
            "service": request.form.get("service"),
            "date": request.form.get("date"),
            "notes": request.form.get("notes"),
            "created_at": datetime.now(timezone.utc)
        }
        bookings_collection.insert_one(new_booking)
        confirmation = new_booking

    return render_template("book.html", services=SERVICES, confirmation=confirmation)

@app.route("/api/services")
def api_services():
    return jsonify({"center": "HappyPaws Care", "services": SERVICES})

if __name__ == "__main__":
    app.run(debug=True)