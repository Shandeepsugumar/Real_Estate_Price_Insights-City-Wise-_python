import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os
from datetime import datetime


class RealEstateVisualizer:    
    def __init__(self, dataframe):

        self.df = dataframe
        
        sns.set_style("whitegrid")
        sns.set_palette("husl")
        plt.rcParams['figure.figsize'] = (12, 6)
        plt.rcParams['font.size'] = 10
        
        self.output_dir = 'outputs/charts'
        os.makedirs(self.output_dir, exist_ok=True)
        
        print(f"🎨 Visualizer initialized. Charts will be saved to {self.output_dir}/")
    
    def plot_price_distribution(self):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        sns.histplot(data=self.df, x='price_lakhs', kde=True, bins=30, ax=ax1, color='#2E86AB')
        ax1.set_title('Property Price Distribution in Mumbai', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Price (in Lakhs ₹)', fontsize=12)
        ax1.set_ylabel('Frequency', fontsize=12)
        ax1.axvline(self.df['price_lakhs'].mean(), color='red', linestyle='--', label=f"Mean: ₹{self.df['price_lakhs'].mean():.2f}L")
        ax1.axvline(self.df['price_lakhs'].median(), color='green', linestyle='--', label=f"Median: ₹{self.df['price_lakhs'].median():.2f}L")
        ax1.legend()
        
        sns.boxplot(data=self.df, y='price_lakhs', ax=ax2, color='#A23B72')
        ax2.set_title('Price Distribution - Box Plot', fontsize=14, fontweight='bold')
        ax2.set_ylabel('Price (in Lakhs ₹)', fontsize=12)
        
        plt.tight_layout()
        filename = f'{self.output_dir}/01_price_distribution.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"  ✓ Saved: {filename}")
        plt.close()
    
    def plot_locality_comparison(self):
        top_localities = self.df.groupby('locality')['price_lakhs'].mean().sort_values(ascending=False).head(12)
        
        fig, ax = plt.subplots(figsize=(14, 8))
        
        bars = ax.barh(top_localities.index, top_localities.values, color=sns.color_palette("viridis", len(top_localities)))
        
        ax.set_xlabel('Average Price (in Lakhs ₹)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Locality', fontsize=12, fontweight='bold')
        ax.set_title('Top 12 Localities by Average Property Price in Mumbai', fontsize=14, fontweight='bold', pad=20)
        
        for i, (idx, val) in enumerate(top_localities.items()):
            ax.text(val + 2, i, f'₹{val:.2f}L', va='center', fontsize=10)
        
        plt.tight_layout()
        filename = f'{self.output_dir}/02_locality_comparison.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"  ✓ Saved: {filename}")
        plt.close()
    
    def plot_bhk_analysis(self):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        sns.boxplot(data=self.df, x='bhk', y='price_lakhs', ax=ax1, palette='Set2')
        ax1.set_title('Price Distribution by BHK Type', fontsize=14, fontweight='bold')
        ax1.set_xlabel('BHK Type', fontsize=12)
        ax1.set_ylabel('Price (in Lakhs ₹)', fontsize=12)
        ax1.tick_params(axis='x', rotation=45)
        
        sns.violinplot(data=self.df, x='bhk', y='price_lakhs', ax=ax2, palette='muted')
        ax2.set_title('Price Distribution by BHK Type (Violin Plot)', fontsize=14, fontweight='bold')
        ax2.set_xlabel('BHK Type', fontsize=12)
        ax2.set_ylabel('Price (in Lakhs ₹)', fontsize=12)
        ax2.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        filename = f'{self.output_dir}/03_bhk_analysis.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"  ✓ Saved: {filename}")
        plt.close()
    
    def plot_area_vs_price(self):
        fig, ax = plt.subplots(figsize=(12, 8))
        
        for bhk in sorted(self.df['bhk_number'].unique()):
            data = self.df[self.df['bhk_number'] == bhk]
            ax.scatter(data['area_sqft'], data['price_lakhs'], 
                      label=f'{bhk} BHK', alpha=0.6, s=50)
        
        z = np.polyfit(self.df['area_sqft'], self.df['price_lakhs'], 1)
        p = np.poly1d(z)
        ax.plot(self.df['area_sqft'].sort_values(), 
               p(self.df['area_sqft'].sort_values()), 
               "r--", linewidth=2, label='Trend Line')
        
        ax.set_xlabel('Area (Square Feet)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Price (in Lakhs ₹)', fontsize=12, fontweight='bold')
        ax.set_title('Property Area vs Price in Mumbai', fontsize=14, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        filename = f'{self.output_dir}/04_area_vs_price.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"  ✓ Saved: {filename}")
        plt.close()
    
    def plot_price_per_sqft(self):
        top_localities = self.df.groupby('locality')['price_per_sqft'].mean().sort_values(ascending=False).head(15)
        
        fig, ax = plt.subplots(figsize=(14, 8))
        
        colors = sns.color_palette("coolwarm", len(top_localities))
        bars = ax.barh(top_localities.index, top_localities.values, color=colors)
        
        ax.set_xlabel('Average Price per Sq.Ft (₹)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Locality', fontsize=12, fontweight='bold')
        ax.set_title('Top 15 Localities by Price per Square Foot', fontsize=14, fontweight='bold', pad=20)
        
        for i, (idx, val) in enumerate(top_localities.items()):
            ax.text(val + 50, i, f'₹{val:.0f}', va='center', fontsize=10)
        
        plt.tight_layout()
        filename = f'{self.output_dir}/05_price_per_sqft.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"  ✓ Saved: {filename}")
        plt.close()
    
    def plot_property_type_distribution(self):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        type_counts = self.df['property_type'].value_counts()
        colors = sns.color_palette("pastel", len(type_counts))
        ax1.pie(type_counts.values, labels=type_counts.index, autopct='%1.1f%%',
                startangle=90, colors=colors, textprops={'fontsize': 10})
        ax1.set_title('Property Type Distribution', fontsize=14, fontweight='bold')
        
        type_prices = self.df.groupby('property_type')['price_lakhs'].mean().sort_values(ascending=False)
        bars = ax2.bar(range(len(type_prices)), type_prices.values, 
                       color=sns.color_palette("rocket", len(type_prices)))
        ax2.set_xticks(range(len(type_prices)))
        ax2.set_xticklabels(type_prices.index, rotation=45, ha='right')
        ax2.set_ylabel('Average Price (in Lakhs ₹)', fontsize=12)
        ax2.set_title('Average Price by Property Type', fontsize=14, fontweight='bold')
        
        for i, val in enumerate(type_prices.values):
            ax2.text(i, val + 2, f'₹{val:.2f}L', ha='center', fontsize=10)
        
        plt.tight_layout()
        filename = f'{self.output_dir}/06_property_type_analysis.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"  ✓ Saved: {filename}")
        plt.close()
    
    def plot_correlation_heatmap(self):
        numerical_cols = ['price_lakhs', 'area_sqft', 'price_per_sqft', 'bhk_number']
        correlation = self.df[numerical_cols].corr()
        
        fig, ax = plt.subplots(figsize=(10, 8))
        
        sns.heatmap(correlation, annot=True, fmt='.3f', cmap='coolwarm', 
                   center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8},
                   ax=ax)
        
        ax.set_title('Feature Correlation Heatmap', fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        filename = f'{self.output_dir}/07_correlation_heatmap.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"  ✓ Saved: {filename}")
        plt.close()
    
    def plot_bhk_locality_heatmap(self):
        top_10_localities = self.df.groupby('locality')['price_lakhs'].mean().sort_values(ascending=False).head(10).index
        
        filtered_df = self.df[self.df['locality'].isin(top_10_localities)]
        
        pivot_data = filtered_df.pivot_table(
            values='price_lakhs',
            index='locality',
            columns='bhk',
            aggfunc='mean'
        )
        
        fig, ax = plt.subplots(figsize=(12, 8))
        
        sns.heatmap(pivot_data, annot=True, fmt='.1f', cmap='YlOrRd',
                   linewidths=0.5, cbar_kws={'label': 'Average Price (₹ Lakhs)'},
                   ax=ax)
        
        ax.set_title('Average Property Prices: Top 10 Localities vs BHK Type', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xlabel('BHK Type', fontsize=12)
        ax.set_ylabel('Locality', fontsize=12)
        
        plt.tight_layout()
        filename = f'{self.output_dir}/08_bhk_locality_heatmap.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"  ✓ Saved: {filename}")
        plt.close()
    
    def plot_price_category_distribution(self):
        if 'price_category' not in self.df.columns:
            print("  ⚠️ Price category not found. Run data processor first.")
            return
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        category_order = ['Budget', 'Mid-Range', 'Premium', 'Luxury', 'Ultra-Luxury']
        sns.countplot(data=self.df, x='price_category', order=category_order, 
                     palette='viridis', ax=ax1)
        ax1.set_title('Property Count by Price Category', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Price Category', fontsize=12)
        ax1.set_ylabel('Count', fontsize=12)
        ax1.tick_params(axis='x', rotation=45)
        
        for container in ax1.containers:
            ax1.bar_label(container)
        
        top_5_localities = self.df.groupby('locality').size().sort_values(ascending=False).head(5).index
        locality_cat_data = self.df[self.df['locality'].isin(top_5_localities)]
        
        pd.crosstab(locality_cat_data['locality'], 
                   locality_cat_data['price_category']).plot(kind='bar', 
                                                             stacked=True,
                                                             colormap='Spectral',
                                                             ax=ax2)
        ax2.set_title('Price Category Distribution - Top 5 Localities', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Locality', fontsize=12)
        ax2.set_ylabel('Count', fontsize=12)
        ax2.tick_params(axis='x', rotation=45)
        ax2.legend(title='Price Category', bbox_to_anchor=(1.05, 1), loc='upper left')
        
        plt.tight_layout()
        filename = f'{self.output_dir}/09_price_category_distribution.png'
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"  ✓ Saved: {filename}")
        plt.close()
    
    def generate_all_visualizations(self):
        print("\n🎨 Generating Visualizations...")
        print("=" * 60)
        
        self.plot_price_distribution()
        self.plot_locality_comparison()
        self.plot_bhk_analysis()
        self.plot_area_vs_price()
        self.plot_price_per_sqft()
        self.plot_property_type_distribution()
        self.plot_correlation_heatmap()
        self.plot_bhk_locality_heatmap()
        self.plot_price_category_distribution()
        
        print("\n✅ All visualizations generated successfully!")
        print(f"📁 Charts saved in: {self.output_dir}/")


def main():
    print("Visualizer Module - Ready to create visualizations")
    print("Run main.py to execute the full pipeline")


if __name__ == "__main__":
    main()
