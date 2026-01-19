import requests
import os
import uuid

BASE_URL = "http://localhost:8000"
USER_ID = f"test_user_{uuid.uuid4()}"

def print_step(step):
    print(f"\n{'='*50}\n{step}\n{'='*50}")

def test_upload():
    print_step("1. Testing Contract Upload")
    
    # Create a dummy contract file
    with open("test_contract.txt", "w") as f:
        f.write("This is a sample insurance contract. Coverage: 80% for accidents.")
        
    files = {'file': ('test_contract.txt', open('test_contract.txt', 'rb'), 'text/plain')}
    data = {'contract_name': 'Test Accident Policy 2025'}
    headers = {'x-user-id': USER_ID}
    
    try:
        response = requests.post(f"{BASE_URL}/api/contracts/upload", files=files, data=data, headers=headers)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200:
            print("✅ Upload Success")
        else:
            print("❌ Upload Failed")
            exit(1)
    finally:
        os.remove("test_contract.txt")

def test_list():
    print_step("2. Testing List Contracts")
    headers = {'x-user-id': USER_ID}
    
    response = requests.get(f"{BASE_URL}/api/contracts/list", headers=headers)
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Contracts Found: {len(data)}")
    print(data)
    
    if len(data) > 0 and 'filename' in data[0]:
        print("✅ List Success")
    else:
        print("❌ List Failed or Empty")

def test_chat():
    print_step("3. Testing Chat (Claim Analysis)")
    headers = {'x-user-id': USER_ID}
    payload = {
        "message": "I fell and broke my arm at Peking Union Medical College Hospital. Spent 5000 RMB.",
        "history": []
    }
    
    response = requests.post(f"{BASE_URL}/api/chat/message", json=payload, headers=headers)
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Response Type: {data.get('type')}")
    print(f"AI Response: {data.get('response')}")
    
    # Verify Structure
    if data.get('type') == 'claim_result' or data.get('type') == 'text':
        print("✅ Chat Flow Success")
    else:
        print("❌ Unexpected Chat Response")

if __name__ == "__main__":
    print(f"Starting E2E Test for User: {USER_ID}")
    try:
        test_upload()
        test_list()
        test_chat()
        print("\n🎉 All Tests Completed!")
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to Backend. Is it running on port 8000?")
