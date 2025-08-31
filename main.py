import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.text import MIMEText

#SMTP Configurations
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
USERNAME = "your username"
PASSWORD = "your password"

#Headers

headers = {
    "User-Agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
    "Accept-Language" : "en-US"
}


#Webscraping the saved Amazon page
URL = "https://www.trendyol.com/amazon/kindle-basic-2024-11-nesil-16-gb-e-kitap-okuyucu-6-reklamsiz-siyah-p-879917324?boutiqueId=61&merchantId=931395"
request = requests.get(URL)

soup = BeautifulSoup(request.text, "html.parser")

price_tag = soup.find(name="span", class_="discounted")
price=price_tag.get_text()
name_tag = soup.find(name="h1", class_="product-title")
name = name_tag.get_text()

#Creating the email object
sender_email = USERNAME
receiver_email = USERNAME
subject = "Trendyol Ürün Fiyatı Düştü!"
body = f"Takip ettiğin ürün {name} fiyatı şimdi: {price}!"

message = MIMEText(body,"plain")
message["Subject"] = subject
message["From"] = sender_email
message["To"] = receiver_email

#SMTP session
with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
    server.starttls()
    server.login(USERNAME, PASSWORD)
    server.sendmail(sender_email, receiver_email, message.as_string())