import requests

base_url = "http://127.0.0.1:5000"

def send_normal_order():
    url = f"{base_url}/order"
    order_data = {"toppings": ["cheese", "mushroom", "corn"]}
    print("Sending normal pizza order (JSON format)...")
    response = requests.post(url, json=order_data) 
    print("Response code:", response.status_code)
    print("Response body:", response.json())
    return response.json()

def send_customer_order():
    url = f"{base_url}/customer_order"
    user_text = input("👤 Enter your custom pizza request: ")
    print("Sending custom pizza order (Text format)...")
    response = requests.post(url, data=user_text)  
    print("Response code:", response.status_code)
    print("Response body:", response.text) 
    return response.text

if __name__ == "__main__":
    print("Pizza Order Client")
    print("1️. Normal Order (JSON format)")
    print("2️. Custom Order (Text format)")
    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        send_normal_order()
    elif choice == "2":
        send_customer_order()
    else:
        print("Invalid choice")
