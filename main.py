from bs4 import BeautifulSoup
import requests
import smtplib

my_email = "xdeadblues@gmail.com"
password = "PASSWORD"

headers = {
    'Accept-Language': "en-GB,en;q=0.9,pt-PT;q=0.8,pt;q=0.7,en-US;q=0.6",
    'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                  " (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
}

lowest = 500
response = requests.get("https://www.amazon.com/SAMSUNG-Unlocked-Verizon-T-Mobile-Phantom/dp/B0BLQ7CJD4/ref=sr_1_6?"
                        "crid=2RSGK5IAUVHF7&dib=eyJ2IjoiMSJ9.wdivWW6qOCyxLLm1dxasQiZP0F8StnT1aMP7xJ6qU0CMe1cx6JYxaQwC38"
                        "Pn2MprLS_f2UH0A6Y9ZZbHCAsmX3m7aO0j5KsI7p_n9bNoV5BI39ba"
                        "-3O_PN-6J2KOv2LgFQyHE0V8ShGupfeXsAxY6i5euU1jWr7itCeqAmEqARt5IgkhAqDASEMWgDqezDJtUipQ"
                        "Giogr3h180630inbvQOK9VxujobCK9T3q-YBSO4.CmhEWeQDRqSWFMOrkGL2EJJCVPQg5E-xZhT51Cg"
                        "UwAY&dib_tag=se&keywords=samsung%2Bs2"
                        "2%2Bultra&qid=1736273894&sprefix=samsung%2Bs22%2Caps%2C431&sr=8-6&th=1", headers=headers)
print(response.status_code)
print(response.text[:500])
if "captcha" in response.text.lower():
    print("A Amazon está pedindo um CAPTCHA! Tenta usar cookies ou Selenium.")


html_data = response.text
price = int(input("Digite o valor minimo do produto: "))
soup = BeautifulSoup(html_data, "html.parser")

entry_list = soup.find_all(name="span", class_="a-price-whole")
print(entry_list)

print(entry_list[0].getText())
rice = float(entry_list[0].getText().split("$")[1])

if price < lowest:
     with smtplib.SMTP("smtp.gmail.com") as connection:
         connection.starttls()
         connection.login(user=my_email, password=password)
         # Specify UTF-8 encoding in the message header
         message = "SAMSUNG!!!!"
         connection.sendmail(
             from_addr=my_email,
             to_addrs="xdeadblues@gmail.com",
             msg=message.encode("utf-8")  # Encode the message to UTF-8
         )












#entry_list = soup.find_all(name="span", class_="a-offscreen")