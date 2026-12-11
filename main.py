from data_manager import DataManager
from flight_search import FlightSearch
from notification_manager import NotificationManager
from datetime import datetime, timedelta
import time

# ==================== Set up the Flight Search ====================

ORIGIN_CITY = "MEX"

data_manager = DataManager()
sheet_data = data_manager.get_data()
flight_search = FlightSearch()
notification_manager = NotificationManager()

# ==================== Update the Airport Codes in Google Sheet ====================
for city in sheet_data:
    if city["iataCode"] == "":
        iata_code = flight_search.get_destination_code(city["city"])
        data_manager.update_destination_codes(row_id = city["id"], iata_code = iata_code)

sheet_data = data_manager.get_data()
data_manager.destination_data = sheet_data

# ==================== Search for Flights ====================
tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=(2 * 30))

for destination in sheet_data:
    print(f"Getting flights for {destination['city']}...")

    flights = flight_search.check_flights(ORIGIN_CITY, destination["iataCode"], from_time=tomorrow,
                                          to_time=six_month_from_today, is_direct = "true")

    if flights is None or  len(flights['data']) == 0:
        flights = flight_search.check_flights(ORIGIN_CITY, destination["iataCode"], from_time = tomorrow,
                                              to_time = six_month_from_today, is_direct = "false")

    cheapest_flight = data_manager.find_cheapest_flight(flights)
    if float(cheapest_flight['price']) < float(destination['lowestPrice']):
        notification_manager.send_email(data_manager.customers_data, ORIGIN_CITY, cheapest_flight['origin'],
                                destination['iataCode'], cheapest_flight['destination'],
                                cheapest_flight['price'], cheapest_flight['out_date'], cheapest_flight['return_date'])


    # Slowing down requests to avoid rate limit
    time.sleep(2)