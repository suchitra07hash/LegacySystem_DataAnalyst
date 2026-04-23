#!/usr/bin/env python
"""
Test script for LegacySystem_Analyst Agent

This script tests database connectivity and basic functionality
"""

import sys
import logging
from pathlib import Path

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def test_imports():
    """Test that all required modules can be imported"""
    print("\n=== Testing Module Imports ===")
    
    try:
        import sqlalchemy
        logger.info("✓ sqlalchemy imported")
    except ImportError as e:
        logger.error(f"✗ sqlalchemy import failed: {e}")
        return False
    
    try:
        import matplotlib
        logger.info("✓ matplotlib imported")
    except ImportError as e:
        logger.error(f"✗ matplotlib import failed: {e}")
        return False
    
    try:
        from pptx import Presentation
        logger.info("✓ python-pptx imported")
    except ImportError as e:
        logger.error(f"✗ python-pptx import failed: {e}")
        return False
    
    try:
        from legacy_system_analyst_agent import (
            DatabaseAnalyzer,
            ERDiagramGenerator,
            PowerPointReportGenerator,
            LegacySystemAnalyst,
            DatabaseConnectionConfig
        )
        logger.info("✓ legacy_system_analyst_agent imported")
    except ImportError as e:
        logger.error(f"✗ legacy_system_analyst_agent import failed: {e}")
        return False
    
    try:
        from config_manager import ConfigManager
        logger.info("✓ config_manager imported")
    except ImportError as e:
        logger.error(f"✗ config_manager import failed: {e}")
        return False
    
    return True


def test_database_connectivity():
    """Test database connectivity"""
    print("\n=== Testing Database Connectivity ===")
    
    from legacy_system_analyst_agent import DatabaseConnectionConfig, DatabaseAnalyzer
    
    db_path = r"C:\Users\suchitra.sahoo\OneDrive - Accenture\LegacySystem_DataAnalyst\banking.db"
    
    logger.info(f"Database path: {db_path}")
    logger.info(f"Database exists: {Path(db_path).exists()}")
    
    try:
        # Build connection string
        conn_str = DatabaseConnectionConfig.build_connection_string(
            'sqlite',
            {'database_path': db_path}
        )
        logger.info(f"Connection string: {conn_str}")
        
        # Create analyzer
        analyzer = DatabaseAnalyzer(conn_str, 'sqlite')
        
        # Test connection
        if analyzer.connect():
            logger.info("✓ Database connection successful")
            return True
        else:
            logger.error("✗ Database connection failed")
            return False
    
    except Exception as e:
        logger.error(f"✗ Connection test error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_schema_analysis():
    """Test schema analysis"""
    print("\n=== Testing Schema Analysis ===")
    
    from legacy_system_analyst_agent import DatabaseConnectionConfig, DatabaseAnalyzer
    
    db_path = r"C:\Users\suchitra.sahoo\OneDrive - Accenture\LegacySystem_DataAnalyst\banking.db"
    
    try:
        conn_str = DatabaseConnectionConfig.build_connection_string(
            'sqlite',
            {'database_path': db_path}
        )
        
        analyzer = DatabaseAnalyzer(conn_str, 'sqlite')
        
        if not analyzer.connect():
            logger.error("Failed to connect to database")
            return False
        
        logger.info("Starting schema analysis...")
        schema = analyzer.analyze_schema()
        
        if not schema:
            logger.error("Schema analysis returned empty result")
            return False
        
        # Display results
        stats = schema.get('statistics', {})
        logger.info(f"✓ Found {stats.get('total_tables', 0)} tables")
        logger.info(f"✓ Found {stats.get('total_columns', 0)} columns")
        logger.info(f"✓ Found {len(schema.get('relationships', []))} relationships")
        
        # List tables
        tables = schema.get('tables', [])
        if tables:
            logger.info(f"\nTables found:")
            for table in tables[:5]:
                logger.info(f"  • {table['name']} ({len(table['columns'])} columns)")
            if len(tables) > 5:
                logger.info(f"  ... and {len(tables) - 5} more")
        
        return True
    
    except Exception as e:
        logger.error(f"✗ Schema analysis error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_configuration():
    """Test configuration loading"""
    print("\n=== Testing Configuration ===")
    
    try:
        from config_manager import ConfigManager
        
        config = ConfigManager()
        
        db_config = config.get_database_config()
        logger.info(f"✓ Database config loaded: type={db_config['type']}")
        
        email_config = config.get_email_config()
        logger.info(f"✓ Email config loaded: enabled={email_config.get('enabled', False)}")
        
        recipients = config.get_recipients()
        logger.info(f"✓ Recipients loaded: primary={recipients.get('primary')}")
        
        return True
    
    except Exception as e:
        logger.error(f"✗ Configuration test error: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("LegacySystem_Analyst - Component Test Suite")
    print("="*70)
    
    tests = [
        ("Module Imports", test_imports),
        ("Configuration", test_configuration),
        ("Database Connectivity", test_database_connectivity),
        ("Schema Analysis", test_schema_analysis),
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results[test_name] = result
        except Exception as e:
            logger.error(f"✗ {test_name} failed with exception: {e}")
            results[test_name] = False
    
    # Summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    
    passed = 0
    failed = 0
    
    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
        if result:
            passed += 1
        else:
            failed += 1
    
    print("="*70)
    print(f"Total: {passed} passed, {failed} failed")
    print("="*70 + "\n")
    
    if failed == 0:
        print("✓ All tests passed! Agent is ready to use.")
        return 0
    else:
        print(f"✗ {failed} test(s) failed. Please fix the issues above.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
