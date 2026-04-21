#!/usr/bin/env python3
"""
Climate Trend Analyzer
A comprehensive data science project for analyzing climate change trends

This project:
- Generates or loads climate data
- Performs trend analysis on temperature, CO2, and precipitation
- Creates visualizations
- Generates comprehensive reports
"""

import os
import sys
from pathlib import Path

# Import modules
from data_processor import ClimateDataProcessor
from analysis import ClimateAnalyzer
from visualizer import ClimateVisualizer
from report_generator import ReportGenerator


def create_output_directory():
    """Ensure output directory exists"""
    output_dir = Path('output')
    output_dir.mkdir(exist_ok=True)
    
    data_dir = Path('data')
    data_dir.mkdir(exist_ok=True)
    
    return output_dir, data_dir


def main():
    """Main execution function"""
    
    print("=" * 70)
    print("CLIMATE TREND ANALYZER".center(70))
    print("=" * 70)
    print()
    
    # Create directories
    output_dir, data_dir = create_output_directory()
    print(f"✓ Output directory: {output_dir}")
    print(f"✓ Data directory: {data_dir}")
    print()
    
    # Step 1: Data Processing
    print("Step 1: Loading and Processing Data")
    print("-" * 70)
    
    processor = ClimateDataProcessor()
    
    # Generate sample data
    print("Generating sample climate data (2000-2020)...")
    df = processor.generate_sample_data(
        start_year=2000,
        end_year=2020,
        locations=['Global', 'Northern_Hemisphere', 'Southern_Hemisphere']
    )
    print(f"✓ Generated {len(df)} data points across 3 regions")
    print(f"  Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print()
    
    # Save processed data
    data_file = data_dir / 'climate_data.csv'
    processor.save_data(str(data_file))
    print(f"✓ Data saved to: {data_file}")
    print()
    
    # Step 2: Trend Analysis
    print("Step 2: Performing Trend Analysis")
    print("-" * 70)
    
    analyzer = ClimateAnalyzer(df)
    
    print("Analyzing temperature trends...")
    trends = analyzer.analyze_all_trends()
    print("✓ Trend analysis complete")
    
    # Display key findings
    summary = analyzer.get_summary_report()
    for location, metrics in summary.items():
        if metrics['temperature_trend_per_year']:
            print(f"  {location}: {metrics['temperature_trend_per_year']:+.3f}°C/year")
    print()
    
    # Step 3: Create Visualizations
    print("Step 3: Creating Visualizations")
    print("-" * 70)
    
    visualizer = ClimateVisualizer(df)
    
    # Temperature trends plot
    print("Creating temperature trends plot...")
    fig1 = visualizer.plot_temperature_trends(
        save_path=str(output_dir / 'temperature_trends.png')
    )
    print(f"✓ Saved: temperature_trends.png")
    
    # CO2 trends plot
    print("Creating CO2 trends plot...")
    fig2 = visualizer.plot_co2_trends(
        save_path=str(output_dir / 'co2_trends.png')
    )
    print(f"✓ Saved: co2_trends.png")
    
    # Correlation heatmap
    print("Creating correlation heatmap...")
    corr_matrix = analyzer.calculate_correlation()
    fig3 = visualizer.plot_correlation_heatmap(
        corr_matrix,
        save_path=str(output_dir / 'correlation_heatmap.png')
    )
    print(f"✓ Saved: correlation_heatmap.png")
    
    # Comparison plot
    print("Creating temperature vs CO2 comparison...")
    fig4 = visualizer.plot_comparison(
        save_path=str(output_dir / 'temp_vs_co2.png')
    )
    print(f"✓ Saved: temp_vs_co2.png")
    
    # Annual summary
    print("Creating annual summary plot...")
    annual_data = processor.get_annual_summary()
    fig5 = visualizer.plot_annual_summary(
        annual_data,
        save_path=str(output_dir / 'annual_summary.png')
    )
    print(f"✓ Saved: annual_summary.png")
    print()
    
    # Step 4: Generate Reports
    print("Step 4: Generating Reports")
    print("-" * 70)
    
    report_gen = ReportGenerator(processor, analyzer)
    
    # Text report
    print("Generating text report...")
    report_text = report_gen.generate_text_report(
        output_path=str(output_dir / 'analysis_report.txt')
    )
    print(f"✓ Saved: analysis_report.txt")
    print()
    
    # Display summary of report
    print("REPORT SUMMARY:")
    print("-" * 70)
    report_lines = report_text.split('\n')
    # Print first 40 lines of report
    for line in report_lines[:40]:
        print(line)
    print("\n... (see full report in output/analysis_report.txt) ...\n")
    
    # Step 5: Predictions
    print("Step 5: Making Future Predictions")
    print("-" * 70)
    
    print("Predicting temperature for next 5 years...")
    for location in df['Location'].unique():
        predictions = analyzer.predict_future('Temperature_C', years_ahead=5, location=location)
        avg_pred = predictions.mean()
        print(f"  {location}: Average predicted temp = {avg_pred:.2f}°C")
    print()
    
    # Final Summary
    print("=" * 70)
    print("ANALYSIS COMPLETE".center(70))
    print("=" * 70)
    print(f"\nOutput files generated in '{output_dir}' directory:")
    print(f"  ✓ climate_data.csv - Processed dataset")
    print(f"  ✓ temperature_trends.png - Temperature analysis")
    print(f"  ✓ co2_trends.png - CO2 level analysis")
    print(f"  ✓ correlation_heatmap.png - Variable correlations")
    print(f"  ✓ temp_vs_co2.png - Comparison visualization")
    print(f"  ✓ annual_summary.png - Annual statistics")
    print(f"  ✓ analysis_report.txt - Comprehensive report")
    print("\nKey Insights:")
    
    # Print key insights
    for location, metrics in summary.items():
        if metrics['temperature_trend_per_year']:
            temp_trend = metrics['temperature_trend_per_year']
            trend_status = "WARMING" if temp_trend > 0.01 else "COOLING" if temp_trend < -0.01 else "STABLE"
            print(f"  • {location}: {trend_status} ({temp_trend:+.3f}°C/year)")
    
    print("\n" + "=" * 70)


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n✗ Error occurred: {str(e)}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)