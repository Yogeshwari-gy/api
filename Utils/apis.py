import requests



class apis:
    BASE_URL = "https://simple-books-api.click"

    def __init__(self):
        self.base_url = self.BASE_URL
        self.token = None



    def get(self,endpoint,headers=None):
        url = self.base_url + "/" + endpoint
        return requests.get(url,headers=headers)

    # def getsingle(self,endpoint,headers=None):
    #     url = self.base_url + "/" + endpoint
    #     response=requests.get(url,headers=headers)
    #     return response

    def post(self, endpoint, data, headers=None):
        url = self.base_url + "/" + endpoint.lstrip("/")

        # ✅ Only inject the token if it's set and not already in headers
        if self.token:
            headers = headers or {}
            headers.setdefault("Authorization", f"Bearer {self.token}")

        response = requests.post(url, json=data, headers=headers)
        print("POST URL:", url)
        print("Headers:", headers)
        print("Payload:", data)
        print("Status Code:", response.status_code)
        print("Response:", response.text)
        return response

    def register_client(self, client_name, client_email):
        """Registers a new API client and stores the token."""
        url = self.base_url + "/api-clients"
        payload = {
            "clientName": client_name,
            "clientEmail": client_email
        }

        headers = {
            "Content-Type": "application/json"
        }

        response = requests.post(url, json=payload, headers=headers)

        if response.status_code == 201:
            self.token = response.json().get("accessToken")
            print("✅ Token received:", self.token)
        else:
            print(" Failed to register client")
            print("Status:", response.status_code)
            print("Response:", response.text)

        return response

    def get_order(self, endpoint, headers=None):
        url = self.base_url + "/" + endpoint.lstrip("/")

        if self.token:
            headers = headers or {}
            headers.setdefault("Authorization", f"Bearer {self.token}")

        response = requests.get(url, headers=headers)
        return response
    def delete(self, endpoint, headers=None):
        url = self.base_url + "/" + endpoint.lstrip("/")

        if self.token:
            headers = headers or {}
            headers.setdefault("Authorization", f"Bearer {self.token}")

        response = requests.delete(url, headers=headers)
        return response