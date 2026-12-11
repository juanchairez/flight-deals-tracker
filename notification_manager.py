import os
from dotenv import load_dotenv
from twilio.rest import Client
import smtplib

load_dotenv()

class NotificationManager:

    def __init__(self):
        self.account_sid = os.environ['TWILIO_SID']
        self.auth_token = os.environ['TWILIO_TOKEN']
        self.client = Client(self.account_sid, self.auth_token)
        self.whatsapp_number = os.environ['TWILIO_WHATSAPP_NUMBER']
        self.verified_number = os.environ['TWILIO_VERIFIED_NUMBER']
        self.email = os.environ['APP_EMAIL']
        self.password = os.environ['EMAIL_PASSWORD']

    def send_message(self, origin_city, origin_airport, destiny_city, destiny_airport, price, out_date, return_date):
        message = self.client.messages.create(
          from_= self.whatsapp_number,
          body = f"Low price alert!\nOnly {price}USD to fly from {origin_airport} ({origin_city}) to {destiny_airport} "
                 f"({destiny_city}), on {out_date} until {return_date}.",
          to = self.verified_number
        )

    def send_email(self, customers_data, origin_city, origin_airport, destiny_city, destiny_airport, price, out_date,
                   return_date):

        for customer in customers_data.items():
            with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
                connection.starttls()
                connection.login(user = self.email, password = self.password)
                connection.sendmail(
                    from_addr = self.email,
                    to_addrs = customer[1],
                    msg = f'Subject:Hi {customer[0]}\n\nLow price alert!\nOnly ${price}USD to fly from {origin_airport} '
                          f'({origin_city}) to {destiny_airport} ({destiny_city}), on {out_date} until {return_date}.'
                )

