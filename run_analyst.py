#!/usr/bin/env python
"""
LegacySystem_Analyst - Main Orchestration Script

This script serves as the entry point for the LegacySystem_Analyst Agent.
It orchestrates database analysis, report generation, and distribution.

Usage:
    python run_analyst.py                    # Uses config.json
    python run_analyst.py --config myconfig.json
    python run_analyst.py --db-type sqlite --db-path banking.db
    python run_analyst.py --email-recipients user@example.com,colleague@example.com
"""

import os
import sys
import argparse
import logging
from datetime import datetime

from legacy_system_analyst_agent import (
    LegacySystemAnalyst,
    DatabaseConnectionConfig,
    DatabaseAnalyzer,
    ERDiagramGenerator,
    PowerPointReportGenerator,
    EmailReportSender
)
from config_manager import ConfigManager, get_config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('analyst.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class AnalystRunner:
    """Orchestrates the analysis workflow"""
    
    def __init__(self, config_file: str = 'config.json', args: dict = None):
        """
        Initialize runner
        
        Args:
            config_file: Path to configuration file
            args: Command line arguments
        """
        self.config_file = config_file
        self.args = args or {}
        self.config_manager = ConfigManager(config_file)
        self.results = {}
    
    def print_banner(self):
        """Print banner"""
        banner = """
╔═════════════════════════════════════════════════════════════════════════╗
║                   LEGACYSYSTEM_ANALYST AI AGENT                        ║
║                   Database Analysis Orchestrator                       ║
║                                                                         ║
║  Analyze ► Reverse Engineer ► Document ► Report ► Distribute           ║
╚═════════════════════════════════════════════════════════════════════════╝
        """
        print(banner)
    
    def validate_configuration(self) -> bool:
        """Validate configuration before running"""
        logger.info("Validating configuration...")
        
        db_config = self.config_manager.get_database_config()
        db_type = db_config['type']
        params = db_config['params']
        
        if db_type == 'sqlite':
            db_path = params.get('database_path')
            if not db_path:
                logger.error("SQLite database_path not configured")
                return False
            if not os.path.exists(db_path):
                logger.warning(f"SQLite database not found: {db_path}")
                logger.info("The database will be created or used if it exists")
        
        logger.info("✓ Configuration validated")
        return True
    
    def test_database_connection(self) -> bool:
        """Test database connectivity"""
        logger.info("Testing database connection...")
        
        db_config = self.config_manager.get_database_config()
        db_type = db_config['type']
        params = db_config['params']
        
        try:
            connection_string = DatabaseConnectionConfig.build_connection_string(
                db_type, params
            )
            
            analyzer = DatabaseAnalyzer(connection_string, db_type)
            
            if analyzer.connect():
                logger.info("✓ Database connection successful")
                return True
            else:
                logger.error("✗ Database connection failed")
                return False
        
        except Exception as e:
            logger.error(f"✗ Connection test error: {e}")
            return False
    
    def run_analysis(self) -> bool:
        """Run complete analysis workflow"""
        try:
            # Get configuration
            db_config = self.config_manager.get_database_config()
            email_config = self.config_manager.get_email_config()
            output_config = self.config_manager.get_output_config()
            analysis_config = self.config_manager.get_analysis_config()
            
            # Create output directory if needed
            output_dir = output_config.get('output_directory', './')
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            # Initialize analyst
            analyst = LegacySystemAnalyst(
                db_config['type'],
                db_config['params'],
                email_config if email_config.get('enabled') else None
            )
            
            # Run analysis
            logger.info("\n" + "="*70)
            logger.info("Starting database analysis...")
            logger.info("="*70)
            
            result = analyst.run_analysis()
            
            if not result:
                logger.error("Analysis failed")
                return False
            
            # Save result paths
            self.results['schema_info'] = result['schema_info']
            self.results['report_path'] = result['report_path']
            self.results['diagram_path'] = result['diagram_path']
            
            logger.info("="*70)
            logger.info("✓ Analysis completed successfully!")
            logger.info("="*70)
            
            return True
        
        except Exception as e:
            logger.error(f"Analysis error: {e}")
            return False
    
    def send_reports(self) -> bool:
        """Send reports to recipients"""
        if not self.config_manager.get_email_config().get('enabled'):
            logger.info("Email distribution disabled in configuration")
            return True
        
        try:
            email_config = self.config_manager.get_email_config()
            recipients = self.config_manager.get_recipients()
            
            if not email_config.get('password'):
                logger.warning("Email password not configured")
                return False
            
            report_path = self.results.get('report_path')
            if not report_path or not os.path.exists(report_path):
                logger.error("Report not found for sending")
                return False
            
            sender = EmailReportSender(
                email_config.get('sender_email'),
                email_config.get('password')
            )
            
            # Send to primary recipient
            primary = recipients.get('primary')
            if primary:
                logger.info(f"Sending report to {primary}...")
                if sender.send_report(primary, report_path):
                    logger.info(f"✓ Report sent to {primary}")
                else:
                    logger.error(f"✗ Failed to send report to {primary}")
            
            # Send to secondary recipient
            secondary = recipients.get('secondary')
            if secondary and secondary != primary:
                logger.info(f"Sending report to {secondary}...")
                if sender.send_report(secondary, report_path):
                    logger.info(f"✓ Report sent to {secondary}")
                else:
                    logger.error(f"✗ Failed to send report to {secondary}")
            
            return True
        
        except Exception as e:
            logger.error(f"Email distribution error: {e}")
            return False
    
    def generate_summary(self):
        """Generate and display analysis summary"""
        if not self.results:
            return
        
        schema = self.results.get('schema_info', {})
        stats = schema.get('statistics', {})
        
        print("\n" + "="*70)
        print("ANALYSIS SUMMARY")
        print("="*70)
        print(f"Database Type: {schema.get('database_type', 'Unknown').upper()}")
        print(f"Analysis Time: {schema.get('analysis_timestamp', 'Unknown')}")
        print()
        print("SCHEMA STATISTICS:")
        print(f"  • Total Tables: {stats.get('total_tables', 0)}")
        print(f"  • Total Columns: {stats.get('total_columns', 0)}")
        print(f"  • Foreign Keys: {len(schema.get('relationships', []))}")
        print()
        print("OUTPUT ARTIFACTS:")
        print(f"  • Report: {self.results.get('report_path', 'N/A')}")
        print(f"  • Diagram: {self.results.get('diagram_path', 'N/A')}")
        print()
        print("BUSINESS DOMAINS IDENTIFIED:")
        insights = schema.get('business_logic_insights', {})
        for domain, info in insights.items():
            print(f"  • {domain.replace('_', ' ').title()}")
        print()
        print("="*70)
        print("✓ Analysis workflow completed successfully!")
        print("="*70 + "\n")
    
    def run(self) -> int:
        """Execute the complete workflow"""
        self.print_banner()
        
        logger.info(f"Starting LegacySystem_Analyst with config: {self.config_file}")
        
        # Validate configuration
        if not self.validate_configuration():
            logger.error("Configuration validation failed")
            return 1
        
        # Test connection
        if not self.test_database_connection():
            logger.error("Database connection test failed")
            return 1
        
        # Run analysis
        if not self.run_analysis():
            logger.error("Analysis failed")
            return 1
        
        # Send reports
        if not self.send_reports():
            logger.warning("Report distribution had issues")
        
        # Generate summary
        self.generate_summary()
        
        logger.info("✓ Workflow completed successfully")
        return 0


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='LegacySystem_Analyst - Database Analysis Agent',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python run_analyst.py
  python run_analyst.py --config myconfig.json
  python run_analyst.py --db-type sqlite --db-path ./banking.db
  python run_analyst.py --email-enabled --email-password "xxxxx xxxx xxxx xxxx"
        '''
    )
    
    parser.add_argument(
        '--config',
        default='config.json',
        help='Configuration file path (default: config.json)'
    )
    
    parser.add_argument(
        '--db-type',
        choices=['sqlite', 'mysql', 'postgresql', 'mssql'],
        help='Override database type'
    )
    
    parser.add_argument(
        '--db-path',
        help='SQLite database path'
    )
    
    parser.add_argument(
        '--email-enabled',
        action='store_true',
        help='Enable email distribution'
    )
    
    parser.add_argument(
        '--email-password',
        help='Email password for sending reports'
    )
    
    parser.add_argument(
        '--email-recipients',
        help='Comma-separated email recipients'
    )
    
    parser.add_argument(
        '--output-dir',
        help='Output directory for reports'
    )
    
    parser.add_argument(
        '--log-level',
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
        default='INFO',
        help='Logging level'
    )
    
    args = parser.parse_args()
    
    # Adjust logging level
    logging.getLogger().setLevel(getattr(logging, args.log_level))
    
    # Create runner
    runner = AnalystRunner(args.config, vars(args))
    
    # Override config if command line args provided
    if args.db_type or args.db_path:
        if args.db_type == 'sqlite' and args.db_path:
            runner.config_manager.update_database_config(
                'sqlite',
                {'database_path': args.db_path}
            )
    
    if args.email_enabled and args.email_password:
        runner.config_manager.update_email_config({
            'enabled': True,
            'password': args.email_password
        })
    
    # Execute
    return runner.run()


if __name__ == '__main__':
    sys.exit(main())
