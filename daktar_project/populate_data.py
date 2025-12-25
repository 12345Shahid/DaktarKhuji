from chikitsha_kendra.models import Ustad

# Create some dummy doctors
docs = [
    {"naam": "Dr. Strange", "bidya": "Magic Surgery"},
    {"naam": "Dr. Who", "bidya": "Time Travel Medicine"},
    {"naam": "Dr. House", "bidya": "Sarcasm"},
    {"naam": "Kabiraj Moshai", "bidya": "Ayurveda"},
]

for d in docs:
    Ustad.objects.get_or_create(naam=d['naam'], bidya=d['bidya'])

print("Doctors created!")
