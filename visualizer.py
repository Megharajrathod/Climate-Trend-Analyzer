"""
Visualization Module for Climate Trend Analyzer
Creates plots and visualizations for climate data
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime


class ClimateVisualizer:
    """Create visualizations for climate analysis"""
    
    def __init__(self, dataframe):
        self.df = dataframe.copy()
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (14, 10)
    
    def plot_temperature_trends(self, save_path=None):
        """Plot temperature trends over time"""
        fig, axes = plt.subplots(2, 1, figsize=(14, 10))
        
        if 'Location' in self.df.columns:
            locations = self.df['Location'].unique()
            colors = sns.color_palette("husl", len(locations))
            
            for location, color in zip(locations, colors):
                data = self.df[self.df['Location'] == location].sort_values('Date')
                axes[0].plot(data['Date'], data['Temperature_C'], 
                           label=location, alpha=0.6, linewidth=1.5, color=color)
                
                # Add rolling average
                rolling_mean = data['Temperature_C'].rolling(window=12).mean()
                axes[0].plot(data['Date'], rolling_mean, 
                           linestyle='--', linewidth=2, color=color, alpha=0.8)
        else:
            axes[0].plot(self.df['Date'], self.df['Temperature_C'], 
                        alpha=0.6, label='Temperature', linewidth=1.5)
            rolling_mean = self.df['Temperature_C'].rolling(window=12).mean()
            axes[0].plot(self.df['Date'], rolling_mean, 
                        linestyle='--', linewidth=2, label='12-Month Average', color='red')
        
        axes[0].set_xlabel('Date', fontsize=11)
        axes[0].set_ylabel('Temperature (°C)', fontsize=11)
        axes[0].set_title('Temperature Trends Over Time', fontsize=13, fontweight='bold')
        axes[0].legend(loc='best')
        axes[0].grid(True, alpha=0.3)
        
        # Histogram of temperature distribution
        axes[1].hist(self.df['Temperature_C'].dropna(), bins=30, color='skyblue', edgecolor='black', alpha=0.7)
        axes[1].set_xlabel('Temperature (°C)', fontsize=11)
        axes[1].set_ylabel('Frequency', fontsize=11)
        axes[1].set_title('Temperature Distribution', fontsize=13, fontweight='bold')
        axes[1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_co2_trends(self, save_path=None):
        """Plot CO2 level trends"""
        fig, axes = plt.subplots(2, 1, figsize=(14, 10))
        
        if 'Location' in self.df.columns:
            # CO2 is global, so just plot once but color by location
            axes[0].plot(self.df['Date'], self.df['CO2_ppm'], 
                        alpha=0.6, linewidth=1.5, color='green')
            rolling_mean = self.df['CO2_ppm'].rolling(window=12).mean()
            axes[0].plot(self.df['Date'], rolling_mean, 
                        linestyle='--', linewidth=2, label='12-Month Average', color='darkgreen')
        else:
            axes[0].plot(self.df['Date'], self.df['CO2_ppm'], 
                        alpha=0.6, linewidth=1.5, color='green')
            rolling_mean = self.df['CO2_ppm'].rolling(window=12).mean()
            axes[0].plot(self.df['Date'], rolling_mean, 
                        linestyle='--', linewidth=2, label='12-Month Average', color='darkgreen')
        
        axes[0].set_xlabel('Date', fontsize=11)
        axes[0].set_ylabel('CO2 (ppm)', fontsize=11)
        axes[0].set_title('CO2 Levels Over Time', fontsize=13, fontweight='bold')
        axes[0].legend(loc='best')
        axes[0].grid(True, alpha=0.3)
        
        # CO2 distribution
        axes[1].hist(self.df['CO2_ppm'].dropna(), bins=30, color='lightgreen', edgecolor='darkgreen', alpha=0.7)
        axes[1].set_xlabel('CO2 (ppm)', fontsize=11)
        axes[1].set_ylabel('Frequency', fontsize=11)
        axes[1].set_title('CO2 Distribution', fontsize=13, fontweight='bold')
        axes[1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_correlation_heatmap(self, correlation_matrix, save_path=None):
        """Plot correlation heatmap"""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                   center=0, square=True, ax=ax, cbar_kws={'label': 'Correlation'})
        
        ax.set_title('Correlation Matrix - Climate Variables', fontsize=13, fontweight='bold')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_comparison(self, save_path=None):
        """Plot comparison of temperature and CO2"""
        fig, ax1 = plt.subplots(figsize=(14, 7))
        
        if 'Location' in self.df.columns:
            data = self.df[self.df['Location'] == self.df['Location'].unique()[0]].sort_values('Date')
        else:
            data = self.df.sort_values('Date')
        
        # Temperature on left axis
        color1 = 'tab:red'
        ax1.set_xlabel('Date', fontsize=11)
        ax1.set_ylabel('Temperature (°C)', color=color1, fontsize=11)
        ax1.plot(data['Date'], data['Temperature_C'], color=color1, alpha=0.7, linewidth=2)
        ax1.tick_params(axis='y', labelcolor=color1)
        ax1.grid(True, alpha=0.3)
        
        # CO2 on right axis
        ax2 = ax1.twinx()
        color2 = 'tab:green'
        ax2.set_ylabel('CO2 (ppm)', color=color2, fontsize=11)
        ax2.plot(data['Date'], data['CO2_ppm'], color=color2, alpha=0.7, linewidth=2)
        ax2.tick_params(axis='y', labelcolor=color2)
        
        fig.suptitle('Temperature vs CO2 Levels', fontsize=13, fontweight='bold')
        fig.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_annual_summary(self, annual_data, save_path=None):
        """Plot annual summary statistics"""
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        if 'Location' in annual_data.columns:
            locations = annual_data['Location'].unique()
            colors = sns.color_palette("husl", len(locations))
            
            for location, color in zip(locations, colors):
                data = annual_data[annual_data['Location'] == location]
                axes[0, 0].plot(data['Year'], data[('Temperature_C', 'mean')], 
                              marker='o', label=location, color=color, linewidth=2)
        else:
            axes[0, 0].plot(annual_data['Year'], annual_data[('Temperature_C', 'mean')], 
                          marker='o', color='red', linewidth=2)
        
        axes[0, 0].set_title('Annual Mean Temperature', fontsize=12, fontweight='bold')
        axes[0, 0].set_xlabel('Year')
        axes[0, 0].set_ylabel('Temperature (°C)')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        
        # CO2 trend
        if 'Location' in annual_data.columns:
            data = annual_data[annual_data['Location'] == annual_data['Location'].unique()[0]]
        else:
            data = annual_data
        
        axes[0, 1].plot(data['Year'], data[('CO2_ppm', 'mean')], 
                       marker='s', color='green', linewidth=2)
        axes[0, 1].set_title('Annual Mean CO2', fontsize=12, fontweight='bold')
        axes[0, 1].set_xlabel('Year')
        axes[0, 1].set_ylabel('CO2 (ppm)')
        axes[0, 1].grid(True, alpha=0.3)
        
        # Temperature range
        axes[1, 0].fill_between(data['Year'], 
                               data[('Temperature_C', 'min')],
                               data[('Temperature_C', 'max')],
                               alpha=0.3, color='orange', label='Min-Max Range')
        axes[1, 0].plot(data['Year'], data[('Temperature_C', 'mean')], 
                       marker='o', color='red', linewidth=2, label='Mean')
        axes[1, 0].set_title('Annual Temperature Range', fontsize=12, fontweight='bold')
        axes[1, 0].set_xlabel('Year')
        axes[1, 0].set_ylabel('Temperature (°C)')
        axes[1, 0].legend()
        axes[1, 0].grid(True, alpha=0.3)
        
        # Precipitation
        if ('Precipitation_mm', 'sum') in annual_data.columns:
            axes[1, 1].bar(data['Year'], data[('Precipitation_mm', 'sum')], 
                          color='steelblue', alpha=0.7)
            axes[1, 1].set_title('Annual Total Precipitation', fontsize=12, fontweight='bold')
            axes[1, 1].set_xlabel('Year')
            axes[1, 1].set_ylabel('Precipitation (mm)')
            axes[1, 1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
