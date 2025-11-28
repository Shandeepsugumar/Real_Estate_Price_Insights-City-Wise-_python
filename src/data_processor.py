import pandas as pd
import numpy as np
import os
from datetime import datetime


class DataProcessor:  
    def __init__(self, data_source):
        if isinstance(data_source, str):
            self.df = pd.read_csv(data_source)
        elif isinstance(data_source, pd.DataFrame):
            self.df = data_source.copy()
        else:
            raise ValueError("data_source must be a file path or DataFrame")
        
        self.original_shape = self.df.shape
        print(f"📥 Loaded data with shape: {self.original_shape}")
    
    def clean_data(self):
        print("\n🧹 Cleaning data...")
        
        before_dup = len(self.df)
        self.df.drop_duplicates(inplace=True)
        after_dup = len(self.df)
        print(f"  ✓ Removed {before_dup - after_dup} duplicate entries")
        
        before_null = len(self.df)
        self.df.dropna(subset=['price_lakhs', 'area_sqft', 'locality'], inplace=True)
        after_null = len(self.df)
        print(f"  ✓ Removed {before_null - after_null} rows with missing critical data")
        
        self._remove_outliers('price_lakhs')
        self._remove_outliers('area_sqft')
        
        self.df['price_lakhs'] = pd.to_numeric(self.df['price_lakhs'], errors='coerce')
        self.df['area_sqft'] = pd.to_numeric(self.df['area_sqft'], errors='coerce')
        self.df['price_per_sqft'] = pd.to_numeric(self.df['price_per_sqft'], errors='coerce')
        
        print(f"  ✓ Final cleaned data shape: {self.df.shape}")
        
        return self.df
    
    def _remove_outliers(self, column):
        Q1 = self.df[column].quantile(0.25)
        Q3 = self.df[column].quantile(0.75)
        IQR = Q3 - Q1
        
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        before = len(self.df)
        self.df = self.df[(self.df[column] >= lower_bound) & (self.df[column] <= upper_bound)]
        after = len(self.df)
        
        print(f"  ✓ Removed {before - after} outliers from {column}")
    
    def add_features(self):
        print("\n🔧 Adding new features...")
        
        self.df['bhk_number'] = self.df['bhk'].str.extract('(\d+)').astype(int)
        
        self.df['price_category'] = pd.cut(
            self.df['price_lakhs'],
            bins=[0, 50, 100, 150, 200, float('inf')],
            labels=['Budget', 'Mid-Range', 'Premium', 'Luxury', 'Ultra-Luxury']
        )
        
        self.df['area_category'] = pd.cut(
            self.df['area_sqft'],
            bins=[0, 500, 1000, 1500, 2000, float('inf')],
            labels=['Compact', 'Medium', 'Large', 'Very Large', 'Mansion']
        )
        
        median_price_sqft = self.df['price_per_sqft'].median()
        self.df['value_rating'] = self.df['price_per_sqft'].apply(
            lambda x: 'Good Value' if x < median_price_sqft else 'Premium'
        )
        
        print(f"  ✓ Added 5 new features")
        
        return self.df
    
    def get_summary_statistics(self):
        print("\n📊 Summary Statistics:")
        print("=" * 60)
        
        print("\n🔢 Overall Statistics:")
        print(f"  Total Properties: {len(self.df)}")
        print(f"  Average Price: ₹{self.df['price_lakhs'].mean():.2f} Lakhs")
        print(f"  Median Price: ₹{self.df['price_lakhs'].median():.2f} Lakhs")
        print(f"  Price Range: ₹{self.df['price_lakhs'].min():.2f} - ₹{self.df['price_lakhs'].max():.2f} Lakhs")
        print(f"  Average Area: {self.df['area_sqft'].mean():.0f} sq ft")
        print(f"  Average Price/SqFt: ₹{self.df['price_per_sqft'].mean():.2f}")
        
        print("\n🏠 By BHK Type:")
        bhk_summary = self.df.groupby('bhk').agg({
            'price_lakhs': ['count', 'mean', 'median'],
            'area_sqft': 'mean',
            'price_per_sqft': 'mean'
        }).round(2)
        print(bhk_summary)
        
        print("\n📍 Top 10 Localities by Average Price:")
        locality_summary = self.df.groupby('locality')['price_lakhs'].agg(['count', 'mean']).round(2)
        locality_summary = locality_summary.sort_values('mean', ascending=False).head(10)
        print(locality_summary)
        
        print("\n🏢 By Property Type:")
        type_summary = self.df.groupby('property_type').agg({
            'price_lakhs': ['count', 'mean'],
            'area_sqft': 'mean'
        }).round(2)
        print(type_summary)
        
        return {
            'overall': self.df.describe(),
            'by_bhk': bhk_summary,
            'by_locality': locality_summary,
            'by_type': type_summary
        }
    
    def save_processed_data(self, filename=None):
        os.makedirs('data/processed', exist_ok=True)
        
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'data/processed/mumbai_properties_processed_{timestamp}.csv'
        
        self.df.to_csv(filename, index=False)
        print(f"\n💾 Processed data saved to {filename}")
        
        excel_filename = filename.replace('.csv', '.xlsx')
        with pd.ExcelWriter(excel_filename, engine='openpyxl') as writer:
            self.df.to_excel(writer, sheet_name='All Properties', index=False)
            
            bhk_summary = self.df.groupby('bhk').agg({
                'price_lakhs': ['count', 'mean', 'median', 'min', 'max'],
                'area_sqft': ['mean', 'median'],
                'price_per_sqft': ['mean', 'median']
            }).round(2)
            bhk_summary.to_excel(writer, sheet_name='Summary by BHK')
            
            locality_summary = self.df.groupby('locality').agg({
                'price_lakhs': ['count', 'mean', 'median'],
                'area_sqft': 'mean',
                'price_per_sqft': 'mean'
            }).round(2).sort_values(('price_lakhs', 'mean'), ascending=False)
            locality_summary.to_excel(writer, sheet_name='Summary by Locality')
        
        print(f"💾 Excel file saved to {excel_filename}")
        
        return filename
    
    def get_dataframe(self):
        return self.df


def main():
    print("Data Processor Module - Ready to process scraped data")
    print("Run main.py to execute the full pipeline")


if __name__ == "__main__":
    main()
