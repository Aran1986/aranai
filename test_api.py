"""
تست API های Backend
"""

import requests
import json


BASE_URL = "http://localhost:8000"


def test_health():
    """تست سلامت سیستم"""
    print("🔍 Testing /health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("-" * 50)


def test_generate_code():
    """تست تولید کد"""
    print("🔍 Testing /ai/generate endpoint...")
    
    payload = {
        "description": "create a function that adds two numbers",
        "language": "python"
    }
    
    response = requests.post(
        f"{BASE_URL}/ai/generate",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("\n✅ کد تولید شده:")
        print(result["code"])
    else:
        print(f"❌ خطا: {response.text}")
    
    print("-" * 50)


def test_project_structure():
    """تست ساختار پروژه"""
    print("🔍 Testing /project/structure endpoint...")
    response = requests.get(f"{BASE_URL}/project/structure")
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        structure = response.json()
        print(f"Project: {structure['name']}")
        print(f"Files: {len(structure.get('children', []))}")
    else:
        print(f"❌ خطا: {response.text}")
    
    print("-" * 50)


if __name__ == "__main__":
    print("🚀 شروع تست Backend...")
    print("=" * 50)
    
    try:
        # تست 1: سلامت سیستم
        test_health()
        
        # تست 2: ساختار پروژه
        test_project_structure()
        
        # تست 3: تولید کد (مهمترین تست)
        test_generate_code()
        
        print("\n✅ تمام تست‌ها تمام شد!")
        
    except requests.exceptions.ConnectionError:
        print("❌ خطا: Backend در دسترس نیست!")
        print("مطمئن شو که main.py در حال اجراست.")
    except Exception as e:
        print(f"❌ خطای غیرمنتظره: {e}")