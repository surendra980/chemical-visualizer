"""Test PDF endpoint registration"""
import requests
import base64

# Test credentials
username = 'testpdf'
password = 'testpdf123'

# Register user
try:
    response = requests.post('http://localhost:8000/api/auth/register/', json={
        'username': username,
        'password': password
    })
    print(f"Register: {response.status_code}")
except:
    pass

# Login
credentials = base64.b64encode(f"{username}:{password}".encode()).decode()
headers = {'Authorization': f'Basic {credentials}'}

response = requests.post('http://localhost:8000/api/auth/login/', 
                        json={'username': username, 'password': password},
                        headers=headers)
print(f"Login: {response.status_code}")

# Upload a dataset
with open('sample_equipment_data.csv', 'rb') as f:
    response = requests.post('http://localhost:8000/api/datasets/upload/',
                           files={'file': f},
                           headers=headers)
    print(f"Upload: {response.status_code}")
    if response.status_code == 201:
        dataset_id = response.json()['id']
        print(f"Dataset ID: {dataset_id}")
        
        # Try to download PDF
        pdf_url = f'http://localhost:8000/api/datasets/{dataset_id}/download-pdf/'
        print(f"\nTrying: {pdf_url}")
        response = requests.get(pdf_url, headers=headers)
        print(f"PDF Download: {response.status_code}")
        if response.status_code == 200:
            print("✅ PDF download works!")
        else:
            print(f"❌ Error: {response.text[:200]}")
