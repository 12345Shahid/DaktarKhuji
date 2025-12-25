import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000/api"

def test_everything():
    print("Testing DaktarKhuji functions...")
    
    # 1. Get Doctors
    try:
        response = requests.get(f"{BASE_URL}/daktars/")
        if response.status_code == 200:
            doctors = response.json()
            print(f"✅ Success: Found {len(doctors)} doctors.")
            if len(doctors) > 0:
                doc_id = doctors[0]['id']
                print(f"   Selected Doctor ID: {doc_id}")
            else:
                print("❌ Error: No doctors found.")
                return
        else:
            print(f"❌ Error: API returned {response.status_code}")
            return
    except Exception as e:
        print(f"❌ Exception connecting to API: {e}")
        return

    # 2. Book Appointment
    print("Attempting to book...")
    payload = {
        "patient_name": "Test Patient 1",
        "time": "2025-12-25T14:30:00Z",
        "doctor_id": doc_id
    }
    
    try:
        response = requests.post(f"{BASE_URL}/book/", json=payload)
        if response.status_code == 200:
            print("✅ Success: Appointment booked!")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Error: Booking failed {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Exception connecting to API: {e}")

if __name__ == "__main__":
    # Wait a bit for server to start if running in script
    time.sleep(2) 
    test_everything()
