from selenium import webdriver
from bs4 import BeautifulSoup
import pandas as pd
import time
import numpy as np

driver = webdriver.Chrome()
driver.set_page_load_timeout(300)
driver.implicitly_wait(10)
base_url = "https://www.magicbricks.com/flats-in-kolkata-for-sale-pppfs"
names=[]
price=[]
sq=[]
super_area = []
status = []
bathroom = []
floor = []
overlooking = []
facing = []
car_parking = []
balcony = []
society = []
ownership = []
transaction = []

for page in range(1,100):

    url = f"{base_url}?page={page}"
    driver.get(url)

    time.sleep(3)

    last_height = driver.execute_script("return document.body.scrollHeight")

    while True:

        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(5)

        new_height = driver.execute_script("return document.body.scrollHeight")

        if new_height == last_height:
            break

        last_height = new_height


    html = driver.page_source

    soup = BeautifulSoup(html,'html.parser')

    cards = soup.find_all('div',{'class':'mb-srp__card'})
    for card in cards:
        try:
            names.append(card.find('h2').text)
        except:
            names.append(np.nan)

        try:
            price.append((card.find('div',{'class':'mb-srp__card__price--amount'})).text)
        except:
            price.append(np.nan)
        try:
            sq.append((card.find('div',{'class':'mb-srp__card__price--size'})).text)
        except:
            sq.append(np.nan)

        # for i in card.find_all('div', {'class': 'mb-srp__card__summary__list--item'}):
        #     print(i.text)

        sa = np.nan
        st = np.nan
        ba = np.nan
        fl = np.nan
        ov = np.nan
        fc = np.nan
        cp = np.nan
        bl = np.nan
        sc = np.nan
        ow = np.nan
        tr = np.nan

        items = card.select('.mb-srp__card__summary__list--item')

        for item in items:

            label = item.select_one('.mb-srp__card__summary--label')
            value = item.select_one('.mb-srp__card__summary--value')

            if label and value:

                label = label.text.strip().lower()
                value = value.text.strip()

                if label in ['super area', 'carpet area']:
                    sa = value

                elif label == 'status':
                    st = value

                elif label == 'bathroom':
                    ba = value

                elif label == 'floor':
                    fl = value

                elif label == 'overlooking':
                    ov = value

                elif label == 'facing':
                    fc = value

                elif label == 'car parking':
                    cp = value

                elif label == 'balcony':
                    bl = value

                elif label == 'society':
                    sc = value

                elif label == 'ownership':
                    ow = value

                elif label == 'transaction':
                    tr = value

        super_area.append(sa)
        status.append(st)
        bathroom.append(ba)
        floor.append(fl)
        overlooking.append(ov)
        facing.append(fc)
        car_parking.append(cp)
        balcony.append(bl)
        society.append(sc)
        ownership.append(ow)
        transaction.append(tr)


import pandas as pd

df = pd.DataFrame({
    'Name': names,
    'Price': price,
    'Square': sq,
    'Super Area': super_area,
    'Status': status,
    'Bathroom': bathroom,
    'Floor': floor,
    'Overlooking': overlooking,
    'Facing': facing,
    'Car Parking': car_parking,
    'Balcony': balcony,
    'Society': society,
    'Ownership': ownership,
    'Transaction': transaction
})
df.to_csv('kolkata_flats_data.csv', index=False)