"""
Data Processing Module for Climate Trend Analyzer
Handles loading, cleaning, and preprocessing climate data
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta


class ClimateDataProcessor:
    """Process and analyze climate data"""
    
    def __init__(self):
        self.df = None
        self.original_df = None
    
    def generate_sample_data(self, start_year=2000, end_year=2020, locations=None):
        """
        Generate sample climate data for analysis
        
        Parameters:
        -----------
        start_year : int
            Starting year for data generation
        end_year : int
            Ending year for data generation
        locations : list
            List of location names (default: ['Global', 'Northern_Hemisphere', 'Southern_Hemisphere'])
        
        Returns:
        --------
        pd.DataFrame
            Generated climate dataset
        """
        if locations is None:
            locations = ['Global', 'Northern_Hemisphere', 'Southern_Hemisphere']
        
        np.random.seed(42)
        dates = pd.date_range(start=f'{start_year}-01-01', end=f'{end_year}-12-31', freq='MS')
        n_points = len(dates)
        
        data_list = []
        
        for location in locations:
            # Base temperature varies by location
            base_temp = {'Global': 15, 'Northern_Hemisphere': 14, 'Southern_Hemisphere': 16}[location]
            
            # Seasonal variation
            seasonal = base_temp + 5 * np.sin(2 * np.pi * dates.month / 12)
            
            # Warming trend (stronger for global)
            trend_rate = {'Global': 0.02, 'Northern_Hemisphere': 0.025, 'Southern_Hemisphere': 0.015}[location]
            trend = trend_rate * np.arange(n_points)
            
            # Noise
            noise = np.random.normal(0, 0.8, n_points)
            
            temperature = seasonal + trend + noise
            
            # CO2 levels (global, same for all locations)
            co2_base = 350
            co2_trend = 2.5 * np.arange(n_points) / n_points * 50
            co2_noise = np.random.normal(0, 3, n_points)
            co2_levels = co2_base + co2_trend + co2_noise
            
            # Precipitation
            precip_base = 50 + 30 * np.sin(2 * np.pi * dates.month / 12)
            precip_noise = np.random.normal(0, 10, n_points)
            precipitation = np.clip(precip_base + precip_noise, 0, None)
            
            for i, date in enumerate(dates):
                data_list.append({
                    'Date': date,
                    'Location': location,
                    'Temperature_C': temperature[i],
                    'CO2_ppm': co2_levels[i],
                    'Precipitation_mm': precipitation[i]
                })
        
        self.df = pd.DataFrame(data_list)
        self.original_df = self.df.copy()
        
        return self.df
    
    def load_data(self, filepath):
        """Load climate data from CSV file"""
        self.df = pd.read_csv(filepath)
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        self.original_df = self.df.copy()
        return self.df
    
    def clean_data(self, remove_outliers=True, fill_missing=True):
        """
        Clean the climate data
        
        Parameters:
        -----------
        remove_outliers : bool
            Remove statistical outliers using IQR method
        fill_missing : bool
            Fill missing values using interpolation
        """
        if fill_missing:
            numeric_cols = self.df.select_dtypes(include=[np.number]).columns
            self.df[numeric_cols] = self.df[numeric_cols].interpolate(method='linear')
        
        if remove_outliers:
            numeric_cols = self.df.select_dtypes(include=[np.number]).columns
            for col in numeric_cols:
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                self.df = self.df[(self.df[col] >= lower_bound) & (self.df[col] <= upper_bound)]
        
        return self.df
    
    def get_statistics(self):
        """Calculate statistics for the dataset"""
        stats = {}
        for col in ['Temperature_C', 'CO2_ppm', 'Precipitation_mm']:
            if col in self.df.columns:
                stats[col] = {
                    'mean': self.df[col].mean(),
                    'std': self.df[col].std(),
                    'min': self.df[col].min(),
                    'max': self.df[col].max(),
                    'median': self.df[col].median()
                }
        return stats
    
    def calculate_rolling_average(self, column, window=12):
        """Calculate rolling average for smoothing trends"""
        return self.df.groupby('Location')[column].transform(
            lambda x: x.rolling(window=window, center=True).mean()
        ) if 'Location' in self.df.columns else self.df[column].rolling(window=window).mean()
    
    def get_annual_summary(self):
        """Get annual summary statistics"""
        self.df['Year'] = self.df['Date'].dt.year
        
        annual_summary = self.df.groupby(['Year', 'Location']).agg({
            'Temperature_C': ['mean', 'min', 'max'],
            'CO2_ppm': 'mean',
            'Precipitation_mm': 'sum'
        }).reset_index()
        
        return annual_summary
    
    def save_data(self, filepath):
        """Save processed data to CSV"""
        self.df.to_csv(filepath, index=False)
        return filepath
