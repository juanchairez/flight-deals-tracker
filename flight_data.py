import requests
import os

class FlightData:
    #This class is responsible for structuring the flight data.
    def __init__(self, price, origin_airport, destination_airport, out_date, return_date):
        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date
        self.cheapest_flight_available = self.find_cheapest_flight()

    def find_cheapest_flight(self, available_flights_data):
        return available_flights_data
