import requests
from bs4 import BeautifulSoup
import csv
url = "http://books.toscrape.com/"
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all('article', class_='product_pod')
    with open('CodeAlpha_Web_Scraper_Dataset.csv', mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Book Title', 'Price'])
        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text
            
            writer.writerow([title, price])
            
    print("Super! Dataset ready aairuchu. Folder-ah check panni paarunga!")
else:
    print("Website connect aagala. Internet check pannunga.")