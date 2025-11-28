import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from scraper import MagicBricksScraper
from data_processor import DataProcessor
from analyzer import RealEstateAnalyzer
from visualizer import RealEstateVisualizer


def print_header():
    print("\n" + "=" * 70)
    print("🏠 REAL ESTATE PRICE INSIGHTS - MUMBAI".center(70))
    print("=" * 70)
    print("📊 Web Scraping | Data Analysis | Visualization Project")
    print("🛠️  Technologies: Python, BeautifulSoup, Pandas, NumPy, Matplotlib, Seaborn")
    print("=" * 70 + "\n")


def main():
    try:
        print_header()
        
        print("STEP 1: WEB SCRAPING FROM MAGICBRICKS")
        print("-" * 70)
        scraper = MagicBricksScraper(city="mumbai")
        
        scraper.scrape_properties(num_pages=5)
        
        csv_file = scraper.save_to_csv()
        
        raw_df = scraper.get_dataframe()
        print(f"\n✅ Step 1 Complete: Scraped {len(raw_df)} properties\n")
        
        print("\n" + "=" * 70)
        print("STEP 2: DATA PROCESSING & CLEANING")
        print("-" * 70)
        
        processor = DataProcessor(raw_df)
        
        cleaned_df = processor.clean_data()
        
        processed_df = processor.add_features()
        
        processor.get_summary_statistics()
        
        processor.save_processed_data()
        
        print(f"\n✅ Step 2 Complete: Data cleaned and processed\n")
        
        print("\n" + "=" * 70)
        print("STEP 3: STATISTICAL ANALYSIS")
        print("-" * 70)
        
        analyzer = RealEstateAnalyzer(processed_df)
        
        insights = analyzer.generate_insights_report()
        
        print(f"\n✅ Step 3 Complete: Analysis finished\n")
        
        print("\n" + "=" * 70)
        print("STEP 4: DATA VISUALIZATION")
        print("-" * 70)
        
        visualizer = RealEstateVisualizer(processed_df)
        
        visualizer.generate_all_visualizations()
        
        print(f"\n✅ Step 4 Complete: Visualizations created\n")
        
        print("\n" + "=" * 70)
        print("🎉 PROJECT EXECUTION COMPLETE!")
        print("=" * 70)
        print(f"\n📊 Summary:")
        print(f"  • Total Properties Analyzed: {len(processed_df)}")
        print(f"  • City: Mumbai")
        print(f"  • Average Price: ₹{processed_df['price_lakhs'].mean():.2f} Lakhs")
        print(f"  • Price Range: ₹{processed_df['price_lakhs'].min():.2f}L - ₹{processed_df['price_lakhs'].max():.2f}L")
        print(f"  • Number of Localities: {processed_df['locality'].nunique()}")
        print(f"  • Average Area: {processed_df['area_sqft'].mean():.0f} sq.ft")
        print(f"\n📁 Output Files:")
        print(f"  • Raw Data: data/raw/")
        print(f"  • Processed Data: data/processed/")
        print(f"  • Visualizations: outputs/charts/")
        print("\n" + "=" * 70)
        print("✨ Thank you for using Real Estate Price Insights!")
        print("=" * 70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
