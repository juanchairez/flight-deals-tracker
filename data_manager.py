import requests
import os
from dotenv import load_dotenv

load_dotenv()

class DataManager:
    #This class is responsible for comunicate with the Google sheet
    def __init__(self):

        self.sheety_username = os.environ["SHEETY_USERNAME"]
        self.sheet_endpoint1 = os.environ["SHEET_ENDPOINT1"]
        self.sheet_endpoint2 = os.environ["SHEET_ENDPOINT2"]
        self.sheety_url = f"https://api.sheety.co/{self.sheety_username}/flightDeals/"
        self.sheety_headers = {"Authorization" : f"Bearer {os.environ['SHEETY_BEARER']}"}
        self.destination_data = None
        self.customers_data = self.get_customers_data()

    def get_data(self):
        data = requests.get(url = f"{self.sheety_url}{self.sheet_endpoint1}", headers = self.sheety_headers)
        data.raise_for_status()
        data = data.json()
        self.destination_data = data['prices']
        return self.destination_data

    def update_destination_codes(self, row_id, iata_code):
        new_data = {
            "price" : {
                "iataCode" : iata_code
            }
        }
        response = requests.put(url = f"{self.sheety_url}/{row_id}", json = new_data, headers = self.sheety_headers)
        response.raise_for_status()

    def get_customers_data(self):
        data = requests.get(url = f"{self.sheety_url}{self.sheet_endpoint2}", headers = self.sheety_headers)
        data.raise_for_status()
        data = data.json()
        data = { row['whatIsYourFirstName?'] : row['whatIsYourEmail?'] for row in data['users']}
        return data

    def find_cheapest_flight(self, flights_data):
        lowest_price = 99999
        for flight in flights_data['data']:
            price = float(flight["price"]["grandTotal"])
            if price < lowest_price:
                lowest_price = price
                cheapest_flight = {
                    'price' : price,
                    'origin' : flight["itineraries"][0]["segments"][0]["departure"]["iataCode"],
                    'destination' : flight["itineraries"][0]["segments"][0]["arrival"]["iataCode"],
                    'out_date' : flight["itineraries"][0]["segments"][0]["departure"]["at"].split("T")[0],
                    'return_date' : flight["itineraries"][1]["segments"][0]["departure"]["at"].split("T")[0],
                }

            print(f"Lowest price to {cheapest_flight['destination']} is ${lowest_price}")
            return cheapest_flight
