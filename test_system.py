"""
System Test Script - Tests all components
"""
import sys
import time
import requests
import json

def test_backend():
    """Test backend API"""
    print("\n🔍 Testing Backend API...")
    
    try:
        # Test server is running
        response = requests.get('http://localhost:8000/admin/', timeout=5)
        if response.status_code in [200, 302]:
            print("✅ Backend server is running")
        else:
            print(f"⚠️  Backend returned status: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Backend server is not running!")
        print("   Start it with: cd backend && venv\\Scripts\\activate && py manage.py runserver")
        return False
    except Exception as e:
        print(f"❌ Error testing backend: {e}")
        return False
    
    # Test registration
    try:
        test_user = {
            'username': f'testuser_{int(time.time())}',
            'password': 'testpass123',
            'email': 'test@example.com'
        }
        
        response = requests.post(
            'http://localhost:8000/api/auth/register/',
            json=test_user,
            timeout=5
        )
        
        if response.status_code == 201:
            print("✅ User registration works")
            
            # Test login
            import base64
            credentials = base64.b64encode(
                f"{test_user['username']}:{test_user['password']}".encode()
            ).decode()
            
            response = requests.post(
                'http://localhost:8000/api/auth/login/',
                json={'username': test_user['username'], 'password': test_user['password']},
                headers={'Authorization': f'Basic {credentials}'},
                timeout=5
            )
            
            if response.status_code == 200:
                print("✅ User login works")
                return True
            else:
                print(f"⚠️  Login returned status: {response.status_code}")
                return False
        else:
            print(f"⚠️  Registration returned status: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing authentication: {e}")
        return False

def test_frontend():
    """Test web frontend"""
    print("\n🔍 Testing Web Frontend...")
    
    try:
        response = requests.get('http://localhost:3000/', timeout=5)
        if response.status_code == 200:
            print("✅ Web frontend is running")
            return True
        else:
            print(f"⚠️  Frontend returned status: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Web frontend is not running!")
        print("   Start it with: cd frontend-web && npm start")
        return False
    except Exception as e:
        print(f"❌ Error testing frontend: {e}")
        return False

def test_sample_data():
    """Test sample CSV file"""
    print("\n🔍 Testing Sample Data...")
    
    try:
        import os
        csv_path = 'sample_equipment_data.csv'
        
        if os.path.exists(csv_path):
            with open(csv_path, 'r') as f:
                lines = f.readlines()
                if len(lines) > 1:
                    print(f"✅ Sample CSV exists with {len(lines)-1} data rows")
                    return True
                else:
                    print("⚠️  Sample CSV is empty")
                    return False
        else:
            print("❌ Sample CSV file not found!")
            return False
    except Exception as e:
        print(f"❌ Error testing sample data: {e}")
        return False

def main():
    print("="*60)
    print("🚀 Chemical Equipment Visualizer - System Test")
    print("="*60)
    
    results = {
        'Backend': test_backend(),
        'Frontend': test_frontend(),
        'Sample Data': test_sample_data()
    }
    
    print("\n" + "="*60)
    print("📊 Test Results Summary")
    print("="*60)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:20} {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 All tests passed! System is ready!")
        print("\n📝 Next Steps:")
        print("1. Open http://localhost:3000 in your browser")
        print("2. Register a new account")
        print("3. Upload sample_equipment_data.csv")
        print("4. Explore the features!")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\n🔧 Troubleshooting:")
        if not results['Backend']:
            print("- Start backend: cd backend && venv\\Scripts\\activate && py manage.py runserver")
        if not results['Frontend']:
            print("- Start frontend: cd frontend-web && npm start")
    print("="*60)
    
    return 0 if all_passed else 1

if __name__ == '__main__':
    sys.exit(main())
