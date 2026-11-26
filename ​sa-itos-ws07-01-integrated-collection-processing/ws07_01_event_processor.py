events = {
    "E101": {
        "title": "Python Basics",
        "capacity": 3,
        "fee": 5,
        "location": ("Room A", "09:00"),
        "registrations": set()
    },
    "E102": {
        "title": "Digital Skills",
        "capacity": 2,
        "fee": 8,
        "location": ("Room B", "13:00"),
        "registrations": set()
    }
}
participants = {
    "P101": "Alex",
    "P102": "Jordan",
    "P103": "Riley",
    "P104": "Morgan"
}
requests = [
    ("E101", "P01"),
    ("E101", "P02"),
    ("E101", "P01"),
    ("E101", "P03"),
    ("E101", "P04"),
    ("E102", "P03"),
    ("E999", "P04"),
    ("E102", "P99"),
    ("E102", "P04",)
]