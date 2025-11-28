import pandas as pd
import numpy as np
from scipy import stats


class RealEstateAnalyzer:    
    def __init__(self, dataframe):
        self.df = dataframe
        print(f"🔬 Analyzer initialized with {len(self.df)} properties")
    
    def price_analysis(self):
        print("\n💰 Price Analysis:")
        print("=" * 60)
        
        prices = self.df['price_lakhs'].values
        
        mean_price = np.mean(prices)
        median_price = np.median(prices)
        std_price = np.std(prices)
        var_price = np.var(prices)
        
        percentiles = np.percentile(prices, [25, 50, 75, 90, 95])
        
        skewness = stats.skew(prices)
        kurtosis = stats.kurtosis(prices)
        
        print(f"  Mean Price: ₹{mean_price:.2f} Lakhs")
        print(f"  Median Price: ₹{median_price:.2f} Lakhs")
        print(f"  Std Deviation: ₹{std_price:.2f} Lakhs")
        print(f"  Variance: {var_price:.2f}")
        print(f"  Coefficient of Variation: {(std_price/mean_price)*100:.2f}%")
        print(f"\n  Percentiles:")
        print(f"    25th: ₹{percentiles[0]:.2f} Lakhs")
        print(f"    50th: ₹{percentiles[1]:.2f} Lakhs")
        print(f"    75th: ₹{percentiles[2]:.2f} Lakhs")
        print(f"    90th: ₹{percentiles[3]:.2f} Lakhs")
        print(f"    95th: ₹{percentiles[4]:.2f} Lakhs")
        print(f"\n  Distribution:")
        print(f"    Skewness: {skewness:.3f} {'(Right-skewed)' if skewness > 0 else '(Left-skewed)'}")
        print(f"    Kurtosis: {kurtosis:.3f}")
        
        return {
            'mean': mean_price,
            'median': median_price,
            'std': std_price,
            'percentiles': percentiles,
            'skewness': skewness,
            'kurtosis': kurtosis
        }
    
    def locality_insights(self):
        print("\n📍 Locality-wise Insights:")
        print("=" * 60)
        
        locality_stats = self.df.groupby('locality').agg({
            'price_lakhs': ['count', 'mean', 'median', 'std'],
            'price_per_sqft': 'mean',
            'area_sqft': 'mean'
        }).round(2)
        
        locality_stats = locality_stats.sort_values(('price_lakhs', 'mean'), ascending=False)
        
        print("\n🏆 Top 5 Most Expensive Localities:")
        print(locality_stats.head())
        
        print("\n💰 Top 5 Most Affordable Localities:")
        print(locality_stats.tail())
        
        city_avg = self.df['price_lakhs'].mean()
        locality_premium = self.df.groupby('locality')['price_lakhs'].mean()
        locality_premium = ((locality_premium - city_avg) / city_avg * 100).round(2)
        locality_premium = locality_premium.sort_values(ascending=False)
        
        print(f"\n📊 Price Premium/Discount vs City Average (₹{city_avg:.2f}L):")
        print(locality_premium.head(10))
        
        return locality_stats
    
    def bhk_analysis(self):
        print("\n🏠 BHK-wise Analysis:")
        print("=" * 60)
        
        bhk_stats = self.df.groupby('bhk_number').agg({
            'price_lakhs': ['count', 'mean', 'median', 'min', 'max'],
            'area_sqft': ['mean', 'median'],
            'price_per_sqft': 'mean'
        }).round(2)
        
        print(bhk_stats)
        
        print("\n💡 Average Price Per Additional BHK:")
        bhk_means = self.df.groupby('bhk_number')['price_lakhs'].mean().sort_index()
        price_increments = bhk_means.diff().dropna()
        print(price_increments)
        
        return bhk_stats
    
    def correlation_analysis(self):
        print("\n🔗 Correlation Analysis:")
        print("=" * 60)
        
        numerical_cols = ['price_lakhs', 'area_sqft', 'price_per_sqft', 'bhk_number']
        correlation_matrix = self.df[numerical_cols].corr()
        
        print("\nCorrelation Matrix:")
        print(correlation_matrix.round(3))
        
        print("\n📈 Key Correlations:")
        print(f"  Price vs Area: {correlation_matrix.loc['price_lakhs', 'area_sqft']:.3f}")
        print(f"  Price vs BHK: {correlation_matrix.loc['price_lakhs', 'bhk_number']:.3f}")
        print(f"  Price vs Price/SqFt: {correlation_matrix.loc['price_lakhs', 'price_per_sqft']:.3f}")
        
        return correlation_matrix
    
    def property_type_analysis(self):
        print("\n🏢 Property Type Analysis:")
        print("=" * 60)
        
        type_stats = self.df.groupby('property_type').agg({
            'price_lakhs': ['count', 'mean', 'median'],
            'area_sqft': 'mean',
            'price_per_sqft': 'mean'
        }).round(2)
        
        type_stats = type_stats.sort_values(('price_lakhs', 'mean'), ascending=False)
        print(type_stats)
        
        print("\n📊 Property Type Distribution:")
        type_dist = self.df['property_type'].value_counts()
        type_pct = (type_dist / len(self.df) * 100).round(2)
        
        for prop_type, count in type_dist.items():
            print(f"  {prop_type}: {count} ({type_pct[prop_type]}%)")
        
        return type_stats
    
    def price_per_sqft_analysis(self):
        print("\n💵 Price per Sq.Ft Analysis:")
        print("=" * 60)
        
        price_sqft = self.df['price_per_sqft'].values
        
        print(f"  Average: ₹{np.mean(price_sqft):.2f}/sq.ft")
        print(f"  Median: ₹{np.median(price_sqft):.2f}/sq.ft")
        print(f"  Range: ₹{np.min(price_sqft):.2f} - ₹{np.max(price_sqft):.2f}/sq.ft")
        
        locality_price_sqft = self.df.groupby('locality')['price_per_sqft'].mean().sort_values(ascending=False)
        
        print("\n🏆 Top 5 Localities by Price/SqFt:")
        print(locality_price_sqft.head())
        
        print("\n💰 Top 5 Most Affordable Localities by Price/SqFt:")
        print(locality_price_sqft.tail())
        
        return locality_price_sqft
    
    def value_for_money_analysis(self):
        print("\n💎 Value for Money Analysis:")
        print("=" * 60)
        
        self.df['value_score'] = 1 / self.df['price_per_sqft'] * 1000
        
        print("\n🏆 Best Value Properties by BHK:")
        for bhk in sorted(self.df['bhk_number'].unique()):
            bhk_df = self.df[self.df['bhk_number'] == bhk]
            top_value = bhk_df.nsmallest(3, 'price_per_sqft')[['locality', 'price_lakhs', 'area_sqft', 'price_per_sqft']]
            print(f"\n{bhk} BHK:")
            print(top_value.to_string(index=False))
        
        return self.df[['locality', 'bhk', 'price_lakhs', 'area_sqft', 'price_per_sqft', 'value_score']]
    
    def generate_insights_report(self):
        print("\n" + "=" * 60)
        print("📝 COMPREHENSIVE INSIGHTS REPORT - MUMBAI REAL ESTATE")
        print("=" * 60)
        
        price_stats = self.price_analysis()
        locality_stats = self.locality_insights()
        bhk_stats = self.bhk_analysis()
        correlation = self.correlation_analysis()
        type_stats = self.property_type_analysis()
        price_sqft = self.price_per_sqft_analysis()
        value_analysis = self.value_for_money_analysis()
        
        print("\n" + "=" * 60)
        print("✅ Analysis Complete!")
        print("=" * 60)
        
        return {
            'price_stats': price_stats,
            'locality_stats': locality_stats,
            'bhk_stats': bhk_stats,
            'correlation': correlation,
            'type_stats': type_stats,
            'price_sqft': price_sqft
        }


def main():
    print("Analyzer Module - Ready to analyze processed data")
    print("Run main.py to execute the full pipeline")


if __name__ == "__main__":
    main()
