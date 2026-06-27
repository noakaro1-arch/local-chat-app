import requests
import json

def generate_response(prompt_text):
    url = "http://localhost:11434/api/generate"
    
    headers = {
        "Authorization": "Bearer my_dummy_api_key_123",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "qwen2.5:0.5b",
        "prompt": prompt_text,
        "stream": False
    }
    
    try:
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        response.raise_for_status()
        
        result_data = response.json()
        return result_data.get("response", "")
        
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"

if __name__ == "__main__":
    print("Sending message to the model...")
    test_prompt = "Hi, say a short hello!"
    answer = generate_response(test_prompt)
    print("\n--- Model Answer ---")
    print(answer)
    print("-------------------")