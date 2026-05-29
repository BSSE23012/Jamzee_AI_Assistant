import requests

user_message = "Book an Event for tommorrow 4 pm for a meeting with Jamzee"

request_message = {"message": user_message}

url = "http://localhost:5678/webhook-test/b1fd22e6-ca14-40a2-a801-12d965a4a835"

response = requests.post(url, json=request_message)

print(response.status_code)

if(response):
    print(response.json())  