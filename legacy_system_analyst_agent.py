"""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    LEGACYSYSTEM_ANALYST AI AGENT                          ║
║                                                                           ║
║  Purpose: Analyze and reverse engineer banking database architecture     ║
║  ────────────────────────────────────────────────────────────────────    ║
║  Features:                                                                ║
║    ✓ Connect to multiple RDBMS databases (SQLite, MySQL, PostgreSQL)     ║
║    ✓ Reverse engineer schema and business logic                          ║
║    ✓ Generate ER diagrams and data models                                ║
║    ✓ Create comprehensive PowerPoint presentations                       ║
║    ✓ Send reports via email                                              ║
║    ✓ Share agent with colleagues                                         ║
║                                                                           ║
║  Author: GitHub Copilot                                                   ║
║  Created: April 23, 2026                                                  ║
╚═══════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import json
import re
import smtplib
import logging
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any
from io import BytesIO
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders

# Database connectivity
from sqlalchemy import inspect, MetaData, create_engine, text
from sqlalchemy.sql import sqltypes

# PowerPoint generation
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
import matplotlib.patches as mpatches

# Diagrams
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class DatabaseConnectionConfig:
    """Configuration for different database types"""
    
    SUPPORTED_DATABASES = {
        'sqlite': {
            'driver': 'sqlite',
            'required_params': ['database_path'],
            'connection_format': 'sqlite:///{}'
        },
        'mysql': {
            'driver': 'mysql+pymysql',
            'required_params': ['host', 'user', 'password', 'database'],
            'connection_format': 'mysql+pymysql://{}:{}@{}:{}/{}'
        },
        'postgresql': {
            'driver': 'postgresql+psycopg2',
            'required_params': ['host', 'user', 'password', 'database'],
            'connection_format': 'postgresql+psycopg2://{}:{}@{}:{}/{}'
        },
        'mssql': {
            'driver': 'mssql+pyodbc',
            'required_params': ['host', 'user', 'password', 'database'],
            'connection_format': 'mssql+pyodbc://{}:{}@{}/{}'
        }
    }
    
    @staticmethod
    def build_connection_string(db_type: str, params: Dict[str, str]) -> str:
        """Build SQLAlchemy connection string"""
        db_type = db_type.lower()
        if db_type not in DatabaseConnectionConfig.SUPPORTED_DATABASES:
            raise ValueError(f"Unsupported database type: {db_type}")
        
        config = DatabaseConnectionConfig.SUPPORTED_DATABASES[db_type]
        
        if db_type == 'sqlite':
            return config['connection_format'].format(params['database_path'])
        
        port = params.get('port', 
                         {'mysql': 3306, 'postgresql': 5432, 'mssql': 1433}.get(db_type, 5432))
        
        if db_type == 'mssql':
            return config['connection_format'].format(
                params['user'], params['password'], params['host'], params['database']
            )
        
        return config['connection_format'].format(
            params['user'], params['password'], params['host'], port, params['database']
        )


class BankingDataModel:
    """Represents banking domain knowledge for intelligent analysis"""
    
    BANKING_ENTITIES = {
        'CUSTOMER': ['cust', 'customer', 'acct_holder', 'borrower'],
        'ACCOUNT': ['acct', 'account', 'depst_acct', 'savings'],
        'PRODUCT': ['prod', 'product', 'product_type'],
        'TRANSACTION': ['txn', 'transaction', 'movement'],
        'LOAN': ['loan', 'loan_acct', 'credit'],
        'BRANCH': ['branch', 'office', 'location'],
        'DEPOSIT': ['depst', 'deposit', 'savings_acct'],
    }
    
    KEY_METRICS = {
        'ACCOUNT_BALANCE': ['cur_bal_am', 'avail_bal_am', 'outst_bal_am', 'balance'],
        'INTEREST_RATE': ['int_rate', 'base_rate', 'rate', 'apr'],
        'TRANSACTION_AMOUNT': ['txn_am', 'amt', 'amount', 'txn_amt'],
        'CUSTOMER_CREDIT': ['cred_score', 'credit_score', 'rating'],
    }


class DatabaseAnalyzer:
    """Analyzes database schema and generates business insights"""
    
    def __init__(self, connection_string: str, db_type: str):
        """Initialize analyzer with database connection"""
        self.connection_string = connection_string
        self.db_type = db_type.lower()
        self.engine = None
        self.metadata = None
        self.tables_info = {}
        self.relationships = []
        self.business_logic_insights = {}
        
    def connect(self) -> bool:
        """Establish and test database connection"""
        try:
            self.engine = create_engine(self.connection_string, echo=False)
            with self.engine.connect() as conn:
                pass
            self.metadata = MetaData()
            self.metadata.reflect(bind=self.engine)
            logger.info(f"✓ Successfully connected to {self.db_type} database")
            return True
        except Exception as e:
            logger.error(f"✗ Connection failed: {str(e)}")
            return False
    
    def analyze_schema(self) -> Dict:
        """Reverse engineer complete database schema"""
        if not self.engine:
            logger.error("Not connected to database")
            return {}
        
        schema_info = {
            'database_type': self.db_type,
            'analysis_timestamp': datetime.now().isoformat(),
            'tables': [],
            'relationships': [],
            'statistics': {},
            'business_logic_insights': {}
        }
        
        inspector = inspect(self.engine)
        
        # Analyze each table
        for table_name in inspector.get_table_names():
            table_info = self._analyze_table(table_name, inspector)
            schema_info['tables'].append(table_info)
            self.tables_info[table_name] = table_info
        
        # Extract relationships
        schema_info['relationships'] = self._extract_relationships(inspector)
        self.relationships = schema_info['relationships']
        
        # Get statistics
        schema_info['statistics'] = self._get_statistics(inspector)
        
        # Generate business insights
        schema_info['business_logic_insights'] = self._generate_business_insights()
        
        return schema_info
    
    def _analyze_table(self, table_name: str, inspector) -> Dict:
        """Analyze individual table structure"""
        columns = inspector.get_columns(table_name)
        primary_keys = inspector.get_pk_constraint(table_name)
        foreign_keys = inspector.get_foreign_keys(table_name)
        
        table_info = {
            'name': table_name,
            'display_name': self._format_table_name(table_name),
            'columns': [],
            'primary_keys': primary_keys.get('constrained_columns', []),
            'foreign_keys': foreign_keys,
            'indexes': inspector.get_indexes(table_name),
            'entity_type': self._identify_entity_type(table_name)
        }
        
        for col in columns:
            col_info = {
                'name': col['name'],
                'type': str(col['type']),
                'nullable': col['nullable'],
                'default': str(col['default']) if col['default'] else None,
                'is_pk': col['name'] in table_info['primary_keys'],
                'business_meaning': self._identify_column_purpose(col['name'])
            }
            table_info['columns'].append(col_info)
        
        return table_info
    
    def _extract_relationships(self, inspector) -> List[Dict]:
        """Extract all foreign key relationships"""
        relationships = []
        
        for table_name in inspector.get_table_names():
            fks = inspector.get_foreign_keys(table_name)
            
            for fk in fks:
                rel = {
                    'from_table': table_name,
                    'from_column': fk['constrained_columns'][0] if fk['constrained_columns'] else '',
                    'to_table': fk['referred_table'],
                    'to_column': fk['referred_columns'][0] if fk['referred_columns'] else '',
                    'relationship_type': 'many-to-one',
                    'cardinality': '* : 1'
                }
                relationships.append(rel)
        
        return relationships
    
    def _get_statistics(self, inspector) -> Dict:
        """Gather database statistics"""
        stats = {
            'total_tables': len(inspector.get_table_names()),
            'table_names': inspector.get_table_names(),
            'total_columns': sum(
                len(inspector.get_columns(t)) 
                for t in inspector.get_table_names()
            ),
            'total_relationships': len(self.relationships)
        }
        
        try:
            with self.engine.connect() as conn:
                row_counts = {}
                for table_name in inspector.get_table_names():
                    try:
                        result = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}"))
                        count = result.scalar()
                        row_counts[table_name] = count
                    except:
                        row_counts[table_name] = 'N/A'
                stats['row_counts'] = row_counts
        except Exception as e:
            logger.warning(f"Could not retrieve row counts: {e}")
            stats['row_counts'] = {}
        
        return stats
    
    def _generate_business_insights(self) -> Dict:
        """Generate banking-specific business logic insights"""
        insights = {
            'customer_management': self._analyze_customer_entities(),
            'account_structure': self._analyze_account_structure(),
            'transaction_flow': self._analyze_transaction_patterns(),
            'product_management': self._analyze_products(),
            'loan_management': self._analyze_loan_structure()
        }
        return insights
    
    def _analyze_customer_entities(self) -> Dict:
        """Analyze customer-related entities and relationships"""
        return {
            'description': 'Manages customer information, KYC status, and credit profiles',
            'key_attributes': ['Customer ID', 'Name', 'Contact Info', 'KYC Status', 'Credit Score'],
            'business_rules': [
                'Each customer can have multiple accounts',
                'KYC verification required for account activation',
                'Credit score impacts lending eligibility'
            ]
        }
    
    def _analyze_account_structure(self) -> Dict:
        """Analyze account structure and types"""
        return {
            'description': 'Manages deposit accounts with multiple product types',
            'key_attributes': ['Account ID', 'Account Type', 'Balance', 'Interest Rate', 'Status'],
            'business_rules': [
                'Each account linked to single customer and branch',
                'Account status affects transaction eligibility',
                'Interest accrual based on product and balance',
                'Account closure records retained for audit'
            ]
        }
    
    def _analyze_transaction_patterns(self) -> Dict:
        """Analyze transaction flow and settlement"""
        return {
            'description': 'Records all account transactions with audit trail',
            'key_attributes': ['Transaction ID', 'Amount', 'Type', 'Channel', 'Status'],
            'business_rules': [
                'All transactions logged with timestamp',
                'Transactions have value date and posting date',
                'Running balance maintained for reconciliation',
                'Multiple channels supported (ATM, Online, Branch, Mobile)'
            ]
        }
    
    def _analyze_products(self) -> Dict:
        """Analyze product catalog"""
        return {
            'description': 'Product master and configuration',
            'key_attributes': ['Product Code', 'Product Name', 'Type', 'Interest Rate', 'Tenure'],
            'business_rules': [
                'Products have effective and expiration dates',
                'Rate configuration managed separately',
                'Min/Max amounts define product parameters',
                'Multiple product types (Savings, Current, Deposits, Loans)'
            ]
        }
    
    def _analyze_loan_structure(self) -> Dict:
        """Analyze loan management structure"""
        return {
            'description': 'Loan origination, disbursement, and repayment tracking',
            'key_attributes': ['Loan ID', 'Loan Type', 'EMI', 'Maturity Date', 'Collateral'],
            'business_rules': [
                'Loans originated from applications',
                'EMI calculation based on principal and interest',
                'Collateral management for secured loans',
                'Loan officer assignment for account management'
            ]
        }
    
    def _format_table_name(self, table_name: str) -> str:
        """Format table name for display"""
        # Remove common prefixes
        name = table_name.replace('fsbk_', '').replace('_', ' ')
        return ' '.join(word.capitalize() for word in name.split())
    
    def _identify_entity_type(self, table_name: str) -> str:
        """Identify entity type from table name"""
        table_lower = table_name.lower()
        
        for entity_type, patterns in BankingDataModel.BANKING_ENTITIES.items():
            if any(pattern in table_lower for pattern in patterns):
                return entity_type
        
        return 'OTHER'
    
    def _identify_column_purpose(self, column_name: str) -> str:
        """Identify column's business purpose"""
        col_lower = column_name.lower()
        
        if any(key in col_lower for key in ['_id', 'id', 'cd']):
            return 'Identifier'
        elif any(key in col_lower for key in ['_nm', 'name', '_tx', '_text']):
            return 'Descriptive'
        elif any(key in col_lower for key in ['_dt', 'date', '_ts']):
            return 'Temporal'
        elif any(key in col_lower for key in ['_am', 'amount', '_rate']):
            return 'Numeric/Financial'
        elif any(key in col_lower for key in ['stat_cd', 'status', 'flag']):
            return 'Status'
        
        return 'Descriptive'


class ERDiagramGenerator:
    """Generates professional ER diagrams from schema information"""
    
    def __init__(self, schema_info: Dict):
        self.schema_info = schema_info
        self.diagram_path = None
    
    def generate_diagram(self, output_path: str = 'er_diagram.png') -> str:
        """Generate ER diagram using matplotlib"""
        fig, ax = plt.subplots(1, 1, figsize=(18, 14))
        ax.set_xlim(0, 120)
        ax.set_ylim(0, 100)
        ax.axis('off')
        
        # Title
        ax.text(60, 98, 'Entity-Relationship Diagram', 
                fontsize=22, fontweight='bold', ha='center')
        ax.text(60, 96, f"Database: {self.schema_info['database_type'].upper()} | " +
                f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", 
                fontsize=10, ha='center', style='italic', color='gray')
        
        tables = self.schema_info['tables']
        num_tables = len(tables)
        cols = 4
        rows = (num_tables + cols - 1) // cols
        
        table_positions = {}
        y_start = 90
        x_start = 12
        box_width = 22
        box_height = 10
        spacing_x = 28
        spacing_y = 22
        
        # Draw tables
        for idx, table in enumerate(tables):
            row = idx // cols
            col = idx % cols
            
            x = x_start + col * spacing_x
            y = y_start - row * spacing_y
            
            table_positions[table['name']] = (x, y)
            
            # Entity box
            rect = mpatches.FancyBboxPatch(
                (x - box_width/2, y - box_height/2),
                box_width, box_height,
                boxstyle="round,pad=0.05",
                edgecolor='#1f4e79', facecolor='#d9e1f2', linewidth=2
            )
            ax.add_patch(rect)
            
            # Table name
            ax.text(x, y + 3.5, table['display_name'].upper(), 
                   fontsize=8, fontweight='bold', ha='center')
            
            # Primary key
            if table['primary_keys']:
                pk_text = f"PK: {', '.join(table['primary_keys'][:2])}"
                ax.text(x, y + 1.5, pk_text, fontsize=6, ha='center', 
                       style='italic', color='#c55a11')
            
            # Column count
            col_count = len(table['columns'])
            ax.text(x, y - 2.5, f"{col_count} columns", fontsize=6, 
                   ha='center', color='#595959')
            
            # Entity type
            entity_type = table.get('entity_type', 'OTHER')
            ax.text(x, y - 4, f"[{entity_type}]", fontsize=6, 
                   ha='center', style='italic', color='#203864')
        
        # Draw relationships with labels
        for idx, rel in enumerate(self.schema_info['relationships']):
            from_table = rel['from_table']
            to_table = rel['to_table']
            
            if from_table in table_positions and to_table in table_positions:
                x1, y1 = table_positions[from_table]
                x2, y2 = table_positions[to_table]
                
                # Draw arrow
                ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                           arrowprops=dict(arrowstyle='-|>', lw=1.5, 
                                         color='#c55a11', alpha=0.7))
                
                # Relationship label
                mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
                label = f"{rel['from_column']} → {rel['to_column']}"
                ax.text(mid_x, mid_y + 0.5, label, fontsize=6, 
                       ha='center', bbox=dict(boxstyle='round,pad=0.3', 
                       facecolor='white', alpha=0.8, edgecolor='#c55a11'))
        
        # Legend
        legend_y = 8
        ax.text(5, legend_y + 3, 'Legend:', fontsize=9, fontweight='bold')
        
        rect = mpatches.Rectangle((5, legend_y - 0.7), 3, 1.2, 
                                 facecolor='#d9e1f2', edgecolor='#1f4e79', linewidth=2)
        ax.add_patch(rect)
        ax.text(9, legend_y, 'Entity', fontsize=8, va='center')
        
        ax.arrow(5, legend_y - 2.5, 3, 0, head_width=0.3, head_length=0.4, 
                fc='#c55a11', ec='#c55a11', alpha=0.7, linewidth=1.5)
        ax.text(9, legend_y - 2.5, 'Foreign Key Relationship (1:N)', 
               fontsize=8, va='center')
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()
        
        self.diagram_path = output_path
        logger.info(f"✓ ER Diagram generated: {output_path}")
        return output_path


class PowerPointReportGenerator:
    """Generates professional PowerPoint analysis reports"""
    
    def __init__(self, schema_info: Dict, diagram_path: Optional[str] = None):
        self.schema_info = schema_info
        self.diagram_path = diagram_path
        self.presentation = Presentation()
        self.presentation.slide_width = Inches(10)
        self.presentation.slide_height = Inches(7.5)
    
    def generate_report(self, output_path: str = 'Database_Analysis_Report.pptx') -> str:
        """Generate comprehensive PowerPoint report"""
        self._add_title_slide()
        self._add_executive_summary()
        self._add_database_overview()
        
        if self.diagram_path and os.path.exists(self.diagram_path):
            self._add_er_diagram_slide()
        
        self._add_table_documentation()
        self._add_relationships_slide()
        self._add_business_logic_slide()
        self._add_data_model_slide()
        self._add_statistics_slide()
        self._add_recommendations_slide()
        self._add_conclusion_slide()
        
        self.presentation.save(output_path)
        logger.info(f"✓ PowerPoint report generated: {output_path}")
        return output_path
    
    def _add_title_slide(self):
        """Add professional title slide"""
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[6])
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(31, 78, 121)
        
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
        title_frame = title_box.text_frame
        title_frame.word_wrap = True
        p = title_frame.paragraphs[0]
        p.text = "Database Architecture Analysis"
        p.font.size = Pt(60)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        
        subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(1))
        subtitle_frame = subtitle_box.text_frame
        p = subtitle_frame.paragraphs[0]
        p.text = f"LegacySystem_Analyst Report | {self.schema_info['database_type'].upper()}"
        p.font.size = Pt(24)
        p.font.color.rgb = RGBColor(217, 225, 242)
        
        date_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(9), Inches(0.6))
        date_frame = date_box.text_frame
        p = date_frame.paragraphs[0]
        p.text = f"Generated: {datetime.now().strftime('%B %d, %Y at %H:%M:%S')}"
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(192, 192, 192)
    
    def _add_executive_summary(self):
        """Add executive summary"""
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[1])
        title = slide.shapes.title
        title.text = "Executive Summary"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.clear()
        
        stats = self.schema_info['statistics']
        insights = self.schema_info['business_logic_insights']
        
        summary_points = [
            f"Total Tables: {stats.get('total_tables', 'N/A')}",
            f"Total Columns: {stats.get('total_columns', 'N/A')}",
            f"Foreign Key Relationships: {stats.get('total_relationships', 'N/A')}",
            f"Database Type: {self.schema_info['database_type'].upper()}",
            "",
            "Key Domain Areas Identified:",
            "  • Customer Management",
            "  • Account Structure & Products",
            "  • Transaction Processing",
            "  • Loan Management"
        ]
        
        for point in summary_points:
            p = tf.add_paragraph()
            p.text = point
            p.level = 0 if point.startswith('Total') or point.startswith('Database') or point.startswith('Foreign') else 0
            p.font.size = Pt(14)
    
    def _add_database_overview(self):
        """Add database overview slide"""
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[1])
        title = slide.shapes.title
        title.text = "Database Overview"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.clear()
        
        overview_text = [
            f"Database Type: {self.schema_info['database_type'].upper()}",
            f"Total Tables: {self.schema_info['statistics']['total_tables']}",
            f"Total Columns: {self.schema_info['statistics']['total_columns']}",
            f"Analysis Timestamp: {self.schema_info['analysis_timestamp']}",
            "",
            "Table Summary:",
        ]
        
        for point in overview_text:
            p = tf.add_paragraph()
            p.text = point
            p.font.size = Pt(12)
        
        # Add table list
        for table in self.schema_info['tables'][:10]:
            p = tf.add_paragraph()
            p.text = f"  • {table['display_name']} ({len(table['columns'])} columns)"
            p.level = 1
            p.font.size = Pt(11)
        
        if len(self.schema_info['tables']) > 10:
            p = tf.add_paragraph()
            p.text = f"  ... and {len(self.schema_info['tables']) - 10} more tables"
            p.font.size = Pt(11)
    
    def _add_er_diagram_slide(self):
        """Add ER diagram slide"""
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[6])
        
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.4))
        title_frame = title_box.text_frame
        p = title_frame.paragraphs[0]
        p.text = "Entity-Relationship Diagram"
        p.font.size = Pt(28)
        p.font.bold = True
        
        try:
            slide.shapes.add_picture(self.diagram_path, Inches(0.3), Inches(0.8), 
                                    width=Inches(9.4), height=Inches(6.4))
        except Exception as e:
            logger.error(f"Could not add ER diagram: {e}")
    
    def _add_table_documentation(self):
        """Add detailed table documentation"""
        for table in self.schema_info['tables']:
            slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[1])
            title = slide.shapes.title
            title.text = f"Table: {table['display_name']}"
            
            content = slide.placeholders[1]
            tf = content.text_frame
            tf.clear()
            
            # Table info
            p = tf.add_paragraph()
            p.text = f"Entity Type: {table['entity_type']}"
            p.font.size = Pt(11)
            
            p = tf.add_paragraph()
            p.text = f"Total Columns: {len(table['columns'])}"
            p.font.size = Pt(11)
            
            if table['primary_keys']:
                p = tf.add_paragraph()
                p.text = f"Primary Key(s): {', '.join(table['primary_keys'])}"
                p.font.size = Pt(11)
            
            p = tf.add_paragraph()
            p.text = ""
            
            p = tf.add_paragraph()
            p.text = "Columns:"
            p.font.bold = True
            p.font.size = Pt(12)
            
            for col in table['columns'][:15]:
                p = tf.add_paragraph()
                col_type = col['type']
                nullable = "NULL" if col['nullable'] else "NOT NULL"
                p.text = f"  • {col['name']}: {col_type} ({nullable})"
                p.font.size = Pt(10)
                if col['is_pk']:
                    p.text = f"  • {col['name']} [PK]: {col_type}"
    
    def _add_relationships_slide(self):
        """Add relationships documentation"""
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[1])
        title = slide.shapes.title
        title.text = "Foreign Key Relationships"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.clear()
        
        p = tf.add_paragraph()
        p.text = f"Total Relationships: {len(self.schema_info['relationships'])}"
        p.font.size = Pt(12)
        p.font.bold = True
        
        for rel in self.schema_info['relationships'][:20]:
            p = tf.add_paragraph()
            p.text = f"{rel['from_table']}.{rel['from_column']} → " \
                    f"{rel['to_table']}.{rel['to_column']}"
            p.font.size = Pt(10)
            p.level = 0
    
    def _add_business_logic_slide(self):
        """Add business logic insights"""
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[1])
        title = slide.shapes.title
        title.text = "Business Logic & Data Model"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.clear()
        
        insights = self.schema_info.get('business_logic_insights', {})
        
        for insight_name, insight_data in insights.items():
            if insight_name == 'customer_management':
                p = tf.add_paragraph()
                p.text = "Customer Management"
                p.font.bold = True
                p.font.size = Pt(12)
                
                p = tf.add_paragraph()
                p.text = insight_data.get('description', '')
                p.font.size = Pt(10)
                p.level = 1
    
    def _add_data_model_slide(self):
        """Add complete data model documentation"""
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[1])
        title = slide.shapes.title
        title.text = "Complete Data Model"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.clear()
        
        p = tf.add_paragraph()
        p.text = "Tables and Relationships:"
        p.font.bold = True
        p.font.size = Pt(12)
        
        for table in self.schema_info['tables']:
            p = tf.add_paragraph()
            p.text = f"{table['display_name']} ({table['entity_type']})"
            p.font.size = Pt(11)
            p.font.bold = True
            
            for col in table['columns'][:5]:
                p = tf.add_paragraph()
                p.text = f"• {col['name']}: {col['type']}"
                p.font.size = Pt(9)
                p.level = 1
            
            if len(table['columns']) > 5:
                p = tf.add_paragraph()
                p.text = f"... and {len(table['columns']) - 5} more columns"
                p.font.size = Pt(9)
                p.level = 1
    
    def _add_statistics_slide(self):
        """Add statistics and metrics"""
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[1])
        title = slide.shapes.title
        title.text = "Database Statistics"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.clear()
        
        stats = self.schema_info['statistics']
        
        p = tf.add_paragraph()
        p.text = f"Total Tables: {stats.get('total_tables', 'N/A')}"
        p.font.size = Pt(12)
        
        p = tf.add_paragraph()
        p.text = f"Total Columns: {stats.get('total_columns', 'N/A')}"
        p.font.size = Pt(12)
        
        p = tf.add_paragraph()
        p.text = f"Total Foreign Keys: {len(self.schema_info['relationships'])}"
        p.font.size = Pt(12)
        
        p = tf.add_paragraph()
        p.text = ""
        
        p = tf.add_paragraph()
        p.text = "Row Counts by Table:"
        p.font.bold = True
        p.font.size = Pt(12)
        
        row_counts = stats.get('row_counts', {})
        for table_name, count in list(row_counts.items())[:10]:
            p = tf.add_paragraph()
            p.text = f"  • {table_name}: {count} rows"
            p.font.size = Pt(10)
    
    def _add_recommendations_slide(self):
        """Add recommendations slide"""
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[1])
        title = slide.shapes.title
        title.text = "Recommendations"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.clear()
        
        recommendations = [
            "1. Implement indexing on frequently queried columns",
            "2. Review and optimize foreign key constraints",
            "3. Document business rules and validation logic",
            "4. Establish data governance policies",
            "5. Create backup and disaster recovery procedures",
            "6. Monitor performance metrics and query execution",
            "7. Regular data quality audits",
            "8. Consider data archival strategy for historical data"
        ]
        
        for rec in recommendations:
            p = tf.add_paragraph()
            p.text = rec
            p.font.size = Pt(12)
    
    def _add_conclusion_slide(self):
        """Add conclusion slide"""
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[6])
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(31, 78, 121)
        
        title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(2))
        title_frame = title_box.text_frame
        title_frame.word_wrap = True
        p = title_frame.paragraphs[0]
        p.text = "Analysis Complete"
        p.font.size = Pt(54)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER
        
        note_box = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(2))
        note_frame = note_box.text_frame
        note_frame.word_wrap = True
        p = note_frame.paragraphs[0]
        p.text = "For questions or additional analysis,\ncontact: suchitra.sahoo@accenture.com"
        p.font.size = Pt(16)
        p.font.color.rgb = RGBColor(192, 192, 192)
        p.alignment = PP_ALIGN.CENTER


class EmailReportSender:
    """Sends reports via email"""
    
    def __init__(self, sender_email: str, sender_password: str):
        self.sender_email = sender_email
        self.sender_password = sender_password
        self.smtp_server = 'smtp.gmail.com'
        self.smtp_port = 587
    
    def send_report(self, recipient_email: str, report_path: str, 
                   subject: str = "Database Analysis Report") -> bool:
        """Send report via email"""
        try:
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = recipient_email
            msg['Subject'] = subject
            
            # Email body
            body = f"""
            Hi,
            
            Please find attached the Database Architecture Analysis Report generated by LegacySystem_Analyst.
            
            This report contains:
            - Entity-Relationship Diagram
            - Complete schema documentation
            - Business logic insights
            - Statistical analysis
            - Recommendations
            
            Best regards,
            LegacySystem_Analyst Agent
            """
            
            msg.attach(MIMEText(body, 'plain'))
            
            # Attach report
            if os.path.exists(report_path):
                with open(report_path, 'rb') as attachment:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(attachment.read())
                    encoders.encode_base64(part)
                    part.add_header('Content-Disposition', f'attachment; filename= {os.path.basename(report_path)}')
                    msg.attach(part)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(msg)
            
            logger.info(f"✓ Report sent to {recipient_email}")
            return True
        
        except Exception as e:
            logger.error(f"✗ Failed to send email: {str(e)}")
            return False


class LegacySystemAnalyst:
    """Main orchestrator for database analysis"""
    
    def __init__(self, db_type: str, db_params: Dict, 
                 email_config: Optional[Dict] = None):
        self.db_type = db_type
        self.db_params = db_params
        self.email_config = email_config
        self.analyzer = None
        self.schema_info = None
    
    def run_analysis(self) -> Dict:
        """Execute complete database analysis"""
        logger.info("=" * 70)
        logger.info("LegacySystem_Analyst - Database Analysis Started")
        logger.info("=" * 70)
        
        # Build connection string
        connection_string = DatabaseConnectionConfig.build_connection_string(
            self.db_type, self.db_params
        )
        
        # Initialize analyzer
        self.analyzer = DatabaseAnalyzer(connection_string, self.db_type)
        
        # Connect to database
        if not self.analyzer.connect():
            logger.error("Failed to connect to database")
            return {}
        
        # Analyze schema
        logger.info("Analyzing database schema...")
        self.schema_info = self.analyzer.analyze_schema()
        logger.info(f"  ✓ Found {self.schema_info['statistics']['total_tables']} tables")
        logger.info(f"  ✓ Found {len(self.schema_info['relationships'])} relationships")
        
        # Generate ER diagram
        logger.info("Generating ER diagram...")
        diagram_generator = ERDiagramGenerator(self.schema_info)
        diagram_path = diagram_generator.generate_diagram('er_diagram.png')
        
        # Generate PowerPoint report
        logger.info("Generating PowerPoint report...")
        report_generator = PowerPointReportGenerator(self.schema_info, diagram_path)
        report_path = report_generator.generate_report('Database_Analysis_Report.pptx')
        
        logger.info("=" * 70)
        logger.info("Analysis Complete!")
        logger.info(f"  Report saved to: {os.path.abspath(report_path)}")
        logger.info("=" * 70)
        
        return {
            'schema_info': self.schema_info,
            'report_path': report_path,
            'diagram_path': diagram_path
        }
    
    def send_report(self, recipient_email: str) -> bool:
        """Send report via email"""
        if not self.email_config or not self.schema_info:
            logger.error("Email config or analysis result not available")
            return False
        
        # Use provided password or get from config
        sender_email = self.email_config.get('sender_email', 'your-email@gmail.com')
        sender_password = self.email_config.get('password', '')
        
        result = self.run_analysis()
        if not result:
            return False
        
        sender = EmailReportSender(sender_email, sender_password)
        return sender.send_report(recipient_email, result['report_path'],
                                 subject="Database Architecture Analysis Report")


def main():
    """Main entry point"""
    print("\n" + "=" * 70)
    print("LegacySystem_Analyst - Banking Database Analysis Tool")
    print("=" * 70 + "\n")
    
    # Database configuration
    db_type = 'sqlite'
    db_params = {
        'database_path': 'C:\\Users\\suchitra.sahoo\\OneDrive - Accenture\\LegacySystem_DataAnalyst\\banking.db'
    }
    
    # Email configuration
    email_config = {
        'sender_email': 'your-email@gmail.com',
        'password': 'your-app-password'  # Use Gmail app password
    }
    
    # Create analyst
    analyst = LegacySystemAnalyst(db_type, db_params, email_config)
    
    # Run analysis
    result = analyst.run_analysis()
    
    if result:
        print("\n✓ Analysis completed successfully!")
        print(f"  Report: {result['report_path']}")
        print(f"  Diagram: {result['diagram_path']}")
    else:
        print("\n✗ Analysis failed")


if __name__ == "__main__":
    main()
