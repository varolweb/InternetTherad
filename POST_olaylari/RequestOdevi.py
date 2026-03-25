import requests
import pandas as pd
import numpy as np
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"

response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

tables = soup.find_all('table')
table = tables[0] if tables else None

if table is None:
    print("Tablo bulunamadı!")
else:
    # Satırları tara
    x = 0
    for row in table.find_all('tr'):
        if x > 3 and x < 95 and x%3!=0:
           
            if x%3 == 1:  # Başlık satırları
                print(f"Haber : {row.text.strip()}")  
            elif x%3 == 2:  # Detay satırları
                print(f"          {row.text.strip()}")  
        x += 1
