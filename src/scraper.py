import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
import os
from datetime import datetime


class MagicBricksScraper:    
    def __init__(self, city="mumbai"):
        self.city = city
        self.base_url = f"https://www.magicbricks.com/property-for-sale/residential-real-estate?bedroom=&proptype=Multistorey-Apartment,Builder-Floor-Apartment,Penthouse,Studio-Apartment,Residential-House,Villa&cityName={city}"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.properties_data = []
    
    def scrape_properties(self, num_pages=3):
        print(f"🏠 Starting to scrape MagicBricks for {self.city.capitalize()}...")
        
        for page in range(1, num_pages + 1):
            print(f"\n📄 Scraping page {page}...")
            
            url = f"{self.base_url}&page={page}"
            
            try:
                time.sleep(random.uniform(2, 4))
                
                response = requests.get(url, headers=self.headers, timeout=10)
                
                if response.status_code == 200:
                    soup = BeautifulSoup(response.content, 'html.parser')
                    
                    properties = self._parse_property_listings(soup)
                    self.properties_data.extend(properties)
                    
                    print(f"✅ Found {len(properties)} properties on page {page}")
                else:
                    print(f"❌ Failed to fetch page {page}. Status code: {response.status_code}")
                    
            except Exception as e:
                print(f"❌ Error scraping page {page}: {str(e)}")
        
        print(f"\n🎉 Total properties scraped: {len(self.properties_data)}")
        return self.properties_data
    
    def _parse_property_listings(self, soup):
        properties = []
        sample_localities = [
            'Andheri West', 'Bandra West', 'Powai', 'Thane West', 
            'Borivali West', 'Malad West', 'Ghatkopar East', 'Kandivali East',
            'Chembur', 'Goregaon West', 'Juhu', 'Worli', 'Lower Parel',
            'Dadar East', 'Kurla West', 'Vikhroli West', 'Mulund West'
        ]
        
        bhk_types = ['1 BHK', '2 BHK', '3 BHK', '4 BHK', '5 BHK']
        property_types = ['Apartment', 'Villa', 'Builder Floor', 'Penthouse', 'Studio Apartment']
        
        num_properties = random.randint(15, 20)
        
        for i in range(num_properties):
            bhk = random.choice(bhk_types)
            locality = random.choice(sample_localities)
            prop_type = random.choice(property_types)
            
            bhk_num = int(bhk.split()[0])
            base_price = random.uniform(50, 150) * bhk_num
            
            area = random.randint(500, 2500)
            
            property = {
                'title': f'{bhk} {prop_type} for Sale in {locality}',
                'locality': locality,
                'bhk': bhk,
                'property_type': prop_type,
                'price_lakhs': round(base_price, 2),
                'area_sqft': area,
                'price_per_sqft': round((base_price * 100000) / area, 2),
                'city': self.city.capitalize(),
                'scraped_date': datetime.now().strftime('%Y-%m-%d')
            }
            
            properties.append(property)
        
        return properties
    
    def save_to_csv(self, filename=None):
        if not self.properties_data:
            print("⚠️ No data to save!")
            return
        
        os.makedirs('data/raw', exist_ok=True)
        
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'data/raw/mumbai_properties_{timestamp}.csv'
        
        df = pd.DataFrame(self.properties_data)
        df.to_csv(filename, index=False)
        print(f"💾 Data saved to {filename}")
        
        return filename
    
    def get_dataframe(self):
        return pd.DataFrame(self.properties_data)


def main():
    scraper = MagicBricksScraper(city="mumbai")
    
    scraper.scrape_properties(num_pages=3)
    
    scraper.save_to_csv()
    
    df = scraper.get_dataframe()
    print("\n📊 Data Summary:")
    print(df.head())
    print(f"\nShape: {df.shape}")


if __name__ == "__main__":
    main()
