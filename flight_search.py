import os
import requests
from dotenv import load_dotenv

load_dotenv()

class FlightSearch:

    def __init__(self):
        self.amadeus_key = os.environ["AMADEUS_KEY"]
        self.amadeus_secret = os.environ["AMADEUS_SECRET"]
        self.amadeus_api_url = "https://test.api.amadeus.com"
        self._token = self.get_new_token()


    def get_new_token(self):
        token_header = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        token_body = {
            'grant_type': 'client_credentials',
            'client_id': self.amadeus_key,
            'client_secret': self.amadeus_secret
        }
        token_response = requests.post(url = f"{self.amadeus_api_url}/v1/security/oauth2/token",
                                       headers = token_header, data = token_body)
        token_response.raise_for_status()
        #print(f"Your token is {token_response.json()['access_token']}")
        #print(f"Your token expires in {token_response.json()['expires_in']} seconds")

        return token_response.json()['access_token']


    def get_destination_code(self, destination_city_name):
        city_search_headers = {
            "Authorization": f"Bearer {self._token}"
        }
        city_search_body = {
            "keyword": destination_city_name,
            "max": "2",
            "include": "AIRPORTS",
        }
        city_search_response = requests.get(url = f"{self.amadeus_api_url}/v1/reference-data/locations/cities",
                                            headers = city_search_headers, params = city_search_body)
        city_search_response.raise_for_status()
        try:
            code = city_search_response.json()["data"][0]['iataCode']
        except IndexError:
            print(f"IndexError: No airport code found for {destination_city_name}.")
            return "N/A"
        except KeyError:
            print(f"KeyError: No airport code found for {destination_city_name}.")
            return "Not Found"

        return code

    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time, is_direct):
        check_flights_headers = {"Authorization": f"Bearer {self._token}"}

        check_flights_body = {
            "originLocationCode": origin_city_code,
            "destinationLocationCode": destination_city_code,
            "departureDate": from_time.strftime("%Y-%m-%d"),
            "returnDate": to_time.strftime("%Y-%m-%d"),
            "adults": 1,
            "nonStop": is_direct,
            "currencyCode": "USD",
            "max": "10",
        }

        check_flights_response = requests.get(url = f"{self.amadeus_api_url}/v2/shopping/flight-offers",
                                              headers = check_flights_headers, params = check_flights_body)

        if check_flights_response.status_code != 200:
            print(f"check_flights() response code: {check_flights_response.status_code}")
            print("There was a problem with the flight search.\n"
                  "For details on status codes, check the API documentation:\n"
                  "https://developers.amadeus.com/self-service/category/flights/api-doc/flight-offers-search/api"
                  "-reference")
            print("Response body:", check_flights_response.text)
            return None

        return check_flights_response.json()