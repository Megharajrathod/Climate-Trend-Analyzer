"""
Report Generation Module for Climate Trend Analyzer
Generates text and summary reports
"""

from datetime import datetime


class ReportGenerator:
    """Generate analysis reports"""
    
    def __init__(self, data_processor, analyzer):
        self.data_processor = data_processor
        self.analyzer = analyzer
        self.timestamp = datetime.now()
    
    def generate_text_report(self, output_path=None):
        """Generate comprehensive text report"""
        report_lines = []
        
        # Header
        report_lines.append("=" * 80)
        report_lines.append("CLIMATE TREND ANALYZER - COMPREHENSIVE ANALYSIS REPORT".center(80))
        report_lines.append("=" * 80)
        report_lines.append(f"Generated: {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append("")
        
        # Executive Summary
        report_lines.append("EXECUTIVE SUMMARY")
        report_lines.append("-" * 80)
        report_lines.append(f"Data Period: {self.data_processor.df['Date'].min().date()} to {self.data_processor.df['Date'].max().date()}")
        report_lines.append(f"Total Records: {len(self.data_processor.df)}")
        if 'Location' in self.data_processor.df.columns:
            report_lines.append(f"Locations: {', '.join(self.data_processor.df['Location'].unique())}")
        report_lines.append("")
        
        # Dataset Statistics
        report_lines.append("DATASET STATISTICS")
        report_lines.append("-" * 80)
        stats = self.data_processor.get_statistics()
        for variable, stat_dict in stats.items():
            report_lines.append(f"\n{variable}:")
            report_lines.append(f"  Mean:       {stat_dict['mean']:.2f}")
            report_lines.append(f"  Std Dev:    {stat_dict['std']:.2f}")
            report_lines.append(f"  Min:        {stat_dict['min']:.2f}")
            report_lines.append(f"  Max:        {stat_dict['max']:.2f}")
            report_lines.append(f"  Median:     {stat_dict['median']:.2f}")
        report_lines.append("")
        
        # Trend Analysis
        report_lines.append("TREND ANALYSIS")
        report_lines.append("-" * 80)
        
        trends = self.analyzer.analyze_all_trends()
        
        for key, trend_data in trends.items():
            if isinstance(trend_data, dict) and 'slope' in trend_data:
                report_lines.append(f"\n{key}:")
                report_lines.append(f"  Linear Trend: {trend_data['slope']:.6f} units/month")
                report_lines.append(f"  Annual Rate: {trend_data['slope'] * 12:.4f} units/year")
                report_lines.append(f"  R² Value: {trend_data['r_squared']:.4f}")
                report_lines.append(f"  P-value: {trend_data['p_value']:.4e}")
                report_lines.append(f"  Statistical Significance: {'Yes (p < 0.05)' if trend_data['p_value'] < 0.05 else 'No (p >= 0.05)'}")
                report_lines.append(f"  Interpretation: {trend_data['interpretation']}")
            elif isinstance(trend_data, dict):
                report_lines.append(f"\n{key}:")
                for var, data in trend_data.items():
                    if data:
                        report_lines.append(f"  {var}:")
                        report_lines.append(f"    Linear Trend: {data['slope']:.6f} units/month")
                        report_lines.append(f"    Annual Rate: {data['slope'] * 12:.4f} units/year")
                        report_lines.append(f"    R² Value: {data['r_squared']:.4f}")
        
        report_lines.append("")
        
        # Correlation Analysis
        report_lines.append("CORRELATION ANALYSIS")
        report_lines.append("-" * 80)
        corr = self.analyzer.calculate_correlation()
        report_lines.append("\nCorrelation Matrix:")
        report_lines.append(str(corr.round(4)))
        report_lines.append("")
        
        # Key Findings
        report_lines.append("KEY FINDINGS")
        report_lines.append("-" * 80)
        
        summary = self.analyzer.get_summary_report()
        for location, metrics in summary.items():
            report_lines.append(f"\n{location.replace('_', ' ')}:")
            if metrics['temperature_trend_per_year']:
                temp_rate = metrics['temperature_trend_per_year']
                report_lines.append(f"  Temperature Trend: {temp_rate:+.3f}°C/year")
                if temp_rate > 0.01:
                    report_lines.append(f"    >> Significant warming detected")
                elif temp_rate < -0.01:
                    report_lines.append(f"    >> Significant cooling detected")
                else:
                    report_lines.append(f"    >> Relatively stable temperatures")
            
            if metrics['co2_trend_per_year']:
                co2_rate = metrics['co2_trend_per_year']
                report_lines.append(f"  CO2 Trend: {co2_rate:+.3f} ppm/year")
        
        report_lines.append("")
        report_lines.append("=" * 80)
        report_lines.append("END OF REPORT")
        report_lines.append("=" * 80)
        
        report_text = "\n".join(report_lines)
        
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(report_text)
        
        return report_text
    
    def generate_summary_statistics(self):
        """Generate summary statistics dictionary"""
        summary = {
            'generated_at': self.timestamp.isoformat(),
            'data_points': len(self.data_processor.df),
            'date_range': {
                'start': self.data_processor.df['Date'].min().isoformat(),
                'end': self.data_processor.df['Date'].max().isoformat()
            },
            'statistics': self.data_processor.get_statistics(),
            'correlations': self.analyzer.calculate_correlation().to_dict(),
            'trends': self.analyzer.analyze_all_trends()
        }
        return summary
