"""
Analysis Module for Climate Trend Analyzer
Performs trend analysis, correlation analysis, and predictions
"""

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler


class ClimateAnalyzer:
    """Analyze climate data trends"""
    
    def __init__(self, dataframe):
        self.df = dataframe.copy()
        self.trends = {}
        self.correlations = {}
        self.predictions = {}
    
    def calculate_trend(self, column, location=None):
        """
        Calculate linear trend for a column
        
        Returns:
        --------
        dict : Contains slope, intercept, r_value, p_value
        """
        if location and 'Location' in self.df.columns:
            data = self.df[self.df['Location'] == location]
        else:
            data = self.df
        
        # Convert dates to numeric values (days since start)
        x = np.arange(len(data)).reshape(-1, 1)
        y = data[column].values
        
        # Remove NaN values
        mask = ~np.isnan(y)
        x_clean = x[mask]
        y_clean = y[mask]
        
        if len(x_clean) < 2:
            return None
        
        model = LinearRegression()
        model.fit(x_clean, y_clean)
        
        slope = model.coef_[0]
        intercept = model.intercept_
        
        # Calculate R² and p-value
        y_pred = model.predict(x_clean)
        ss_res = np.sum((y_clean - y_pred) ** 2)
        ss_tot = np.sum((y_clean - np.mean(y_clean)) ** 2)
        r_squared = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0
        
        # Calculate p-value using scipy
        slope_error = np.sqrt(ss_res / (len(x_clean) - 2)) / np.sqrt(np.sum(x_clean ** 2) - len(x_clean) * np.mean(x_clean) ** 2)
        t_stat = slope / slope_error if slope_error != 0 else 0
        p_value = 2 * (1 - stats.t.cdf(np.abs(t_stat), len(x_clean) - 2))
        
        return {
            'slope': slope,
            'intercept': intercept,
            'r_squared': r_squared,
            'p_value': p_value,
            'interpretation': 'Significant warming' if slope > 0 and p_value < 0.05 else 'No significant trend'
        }
    
    def analyze_all_trends(self):
        """Analyze trends for all numerical columns and locations"""
        results = {}
        
        if 'Location' in self.df.columns:
            for location in self.df['Location'].unique():
                results[location] = {}
                for col in ['Temperature_C', 'CO2_ppm', 'Precipitation_mm']:
                    if col in self.df.columns:
                        results[location][col] = self.calculate_trend(col, location)
        else:
            for col in ['Temperature_C', 'CO2_ppm', 'Precipitation_mm']:
                if col in self.df.columns:
                    results[col] = self.calculate_trend(col)
        
        self.trends = results
        return results
    
    def calculate_correlation(self):
        """Calculate correlation between variables"""
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        corr_matrix = self.df[numeric_cols].corr()
        self.correlations = corr_matrix
        return corr_matrix
    
    def predict_future(self, column, years_ahead=5, location=None):
        """
        Predict future values using linear regression
        
        Parameters:
        -----------
        column : str
            Column to predict
        years_ahead : int
            Number of years to predict into the future
        location : str
            Location for prediction (if applicable)
        
        Returns:
        --------
        np.ndarray
            Predicted values
        """
        if location and 'Location' in self.df.columns:
            data = self.df[self.df['Location'] == location].sort_values('Date')
        else:
            data = self.df.sort_values('Date')
        
        x = np.arange(len(data)).reshape(-1, 1)
        y = data[column].values
        
        # Remove NaN
        mask = ~np.isnan(y)
        x_clean = x[mask]
        y_clean = y[mask]
        
        model = LinearRegression()
        model.fit(x_clean, y_clean)
        
        # Predict for future months
        months_ahead = years_ahead * 12
        future_x = np.arange(len(data), len(data) + months_ahead).reshape(-1, 1)
        predictions = model.predict(future_x)
        
        self.predictions[f'{column}_{location}' if location else column] = predictions
        
        return predictions
    
    def get_rate_of_change(self, column, location=None):
        """
        Calculate rate of change per year
        
        Returns:
        --------
        float : Rate of change per year
        """
        trend = self.calculate_trend(column, location)
        if trend is None:
            return None
        
        # Convert from per-month to per-year rate
        months_per_year = 12
        annual_rate = trend['slope'] * months_per_year
        
        return annual_rate
    
    def get_summary_report(self):
        """Generate summary report of analysis"""
        report = {}
        
        if 'Location' in self.df.columns:
            for location in self.df['Location'].unique():
                report[location] = {
                    'temperature_trend_per_year': self.get_rate_of_change('Temperature_C', location),
                    'co2_trend_per_year': self.get_rate_of_change('CO2_ppm', location)
                }
        else:
            report['global'] = {
                'temperature_trend_per_year': self.get_rate_of_change('Temperature_C'),
                'co2_trend_per_year': self.get_rate_of_change('CO2_ppm')
            }
        
        return report
