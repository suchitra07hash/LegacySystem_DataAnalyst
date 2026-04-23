# LegacySystem_Analyst AI Agent - Instructions & User Guide

## 📋 Table of Contents
1. [Overview](#overview)
2. [Features](#features)
3. [Getting Started](#getting-started)
4. [Configuration](#configuration)
5. [Usage Guide](#usage-guide)
6. [Output Artifacts](#output-artifacts)
7. [Troubleshooting](#troubleshooting)
8. [Best Practices](#best-practices)
9. [Architecture Details](#architecture-details)

---

## Overview

**LegacySystem_Analyst** is an intelligent AI Agent designed to analyze, reverse-engineer, and document complex banking database architectures. It's specifically optimized for financial systems but works with any RDBMS database.

### Purpose
- Automatically discover and document database schema
- Analyze business logic embedded in data structures
- Generate professional technical documentation
- Create visual Entity-Relationship (ER) diagrams
- Identify relationships, constraints, and patterns
- Produce comprehensive PowerPoint reports

### Target Audience
- Database Architects
- Business Analysts
- IT Operations teams
- Finance & Banking professionals
- System Migration specialists

---

## Features

### 🔌 Multi-RDBMS Support
The agent connects to:
- **SQLite** - Local file-based database (development/testing)
- **MySQL/MariaDB** - Open-source relational database
- **PostgreSQL** - Enterprise-grade database
- **Microsoft SQL Server** - Enterprise database

### 📊 Analysis Capabilities

#### Schema Analysis
- Automatic discovery of all tables and columns
- Identification of primary keys and constraints
- Detection of foreign key relationships
- Index and optimization analysis
- Column data type classification

#### Business Logic Recognition
- **Customer Management** - Customer entities and hierarchies
- **Account Structure** - Product-account relationships
- **Transaction Processing** - Transaction flow and settlement
- **Loan Management** - Loan origination and repayment
- **Branch Operations** - Multi-branch organization

#### Intelligent Classification
- Entity type identification (Customer, Account, Product, etc.)
- Column purpose recognition (Identifier, Temporal, Financial, Status)
- Relationship cardinality detection (1:1, 1:N, N:N)
- Business domain mapping

### 📈 Report Generation
- Professional PowerPoint presentations
- ER diagrams with visual relationships
- Complete data model documentation
- Statistical analysis and metrics
- Row count analysis by table
- Business insights and recommendations

### 📧 Distribution
- Email reports to stakeholders
- Share analysis with colleagues
- Secure attachment handling
- Professional email templates

---

## Getting Started

### Prerequisites
```bash
# Python 3.8 or higher
python --version

# Required packages (from requirements.txt)
pip install -r requirements.txt
```

### Installation

1. **Clone/Copy the agent files**
   ```bash
   # Ensure these files are in your workspace:
   - legacy_system_analyst_agent.py
   - AGENT_INSTRUCTIONS.md
   - requirements.txt
   ```

2. **Install dependencies**
   ```bash
   pip install sqlalchemy pptx matplotlib psycopg2-binary pymysql
   ```

3. **Verify installation**
   ```bash
   python -c "from legacy_system_analyst_agent import LegacySystemAnalyst; print('✓ Agent installed successfully')"
   ```

---

## Configuration

### Database Connection

#### SQLite Configuration
```python
db_params = {
    'database_path': 'C:\\path\\to\\banking.db'
}
```

#### MySQL Configuration
```python
db_params = {
    'host': 'localhost',
    'user': 'username',
    'password': 'password',
    'database': 'banking_db',
    'port': 3306  # Optional, defaults to 3306
}
```

#### PostgreSQL Configuration
```python
db_params = {
    'host': 'localhost',
    'user': 'username',
    'password': 'password',
    'database': 'banking_db',
    'port': 5432  # Optional, defaults to 5432
}
```

#### MSSQL Configuration
```python
db_params = {
    'host': 'localhost',
    'user': 'username',
    'password': 'password',
    'database': 'banking_db',
    'port': 1433  # Optional, defaults to 1433
}
```

### Email Configuration (Gmail)

1. **Enable Gmail App Password**
   - Go to: https://myaccount.google.com/apppasswords
   - Select "Mail" and "Windows Computer"
   - Generate and copy the 16-character password

2. **Configure in Python**
   ```python
   email_config = {
       'sender_email': 'your-email@gmail.com',
       'password': 'xxxx xxxx xxxx xxxx'  # Your App Password
   }
   ```

---

## Usage Guide

### Basic Usage

#### Method 1: Python Script
```python
from legacy_system_analyst_agent import LegacySystemAnalyst

# Configure database
db_params = {
    'database_path': 'C:\\path\\to\\banking.db'
}

# Configure email
email_config = {
    'sender_email': 'your-email@gmail.com',
    'password': 'your-app-password'
}

# Create analyst instance
analyst = LegacySystemAnalyst('sqlite', db_params, email_config)

# Run analysis
result = analyst.run_analysis()

# Send report
analyst.send_report('colleague@accenture.com')

print(f"Report saved to: {result['report_path']}")
print(f"Diagram saved to: {result['diagram_path']}")
```

#### Method 2: Command Line
```bash
python legacy_system_analyst_agent.py
```

### Advanced Usage

#### Custom Analysis with Specific Components
```python
from legacy_system_analyst_agent import (
    DatabaseConnectionConfig,
    DatabaseAnalyzer,
    ERDiagramGenerator,
    PowerPointReportGenerator,
    EmailReportSender
)

# Build connection string
conn_str = DatabaseConnectionConfig.build_connection_string('sqlite', {
    'database_path': 'banking.db'
})

# Create analyzer
analyzer = DatabaseAnalyzer(conn_str, 'sqlite')
analyzer.connect()

# Get schema information
schema = analyzer.analyze_schema()

# Generate diagram
diagram_gen = ERDiagramGenerator(schema)
diagram_path = diagram_gen.generate_diagram('custom_diagram.png')

# Generate report
report_gen = PowerPointReportGenerator(schema, diagram_path)
report_path = report_gen.generate_report('custom_report.pptx')

# Send via email
sender = EmailReportSender('your@gmail.com', 'app-password')
sender.send_report('recipient@company.com', report_path)
```

---

## Output Artifacts

### 1. ER Diagram (er_diagram.png)
- **Format:** High-resolution PNG image (300 DPI)
- **Content:**
  - All tables as entities
  - Foreign key relationships with cardinality
  - Entity types (Customer, Account, etc.)
  - Primary key indicators
  - Column counts
- **Size:** Typically 3000x2400 pixels

### 2. PowerPoint Report (Database_Analysis_Report.pptx)
- **Slide 1:** Title slide with analysis details
- **Slide 2:** Executive summary
- **Slide 3:** Database overview
- **Slide 4:** ER diagram (visual)
- **Slides 5+:** Detailed table documentation
- **Relationships Slide:** Foreign key mapping
- **Business Logic Slide:** Domain insights
- **Statistics Slide:** Row counts and metrics
- **Recommendations Slide:** Best practices
- **Conclusion:** Summary and contact info

### 3. Analysis JSON (schema_info)
Internal representation containing:
```json
{
  "database_type": "sqlite",
  "analysis_timestamp": "2026-04-23T10:30:00",
  "tables": [...],
  "relationships": [...],
  "statistics": {...},
  "business_logic_insights": {...}
}
```

---

## Troubleshooting

### Connection Issues

**Problem:** "Failed to connect to database"
```
Solution:
1. Verify database file/server is accessible
2. Check connection parameters (host, port, credentials)
3. Ensure firewall allows connection
4. Test connection independently first
```

**Problem:** "ModuleNotFoundError: No module named 'sqlalchemy'"
```
Solution:
pip install sqlalchemy
pip install pymysql  # For MySQL
pip install psycopg2-binary  # For PostgreSQL
```

### Report Generation Issues

**Problem:** "ER diagram not found in report"
```
Solution:
1. Ensure matplotlib is installed
2. Check disk space for PNG generation
3. Verify write permissions in working directory
```

**Problem:** "PowerPoint generation fails"
```
Solution:
1. Install python-pptx: pip install python-pptx
2. Check available disk space
3. Ensure Python 3.8 or higher
```

### Email Issues

**Problem:** "Failed to send email: Authentication failed"
```
Solution:
1. Use Gmail App Password (not regular password)
2. Generate at: https://myaccount.google.com/apppasswords
3. Ensure "Less secure apps" is not blocking (if using regular password)
4. Check internet connection
```

**Problem:** "SMTP Connection timeout"
```
Solution:
1. Check firewall allows port 587
2. Verify Gmail SMTP settings (smtp.gmail.com:587)
3. Try with VPN if corporate network blocks SMTP
```

---

## Best Practices

### 1. Database Selection
- **Development:** Use SQLite for quick testing
- **Production:** Connect to actual database
- **Large DBs:** Use PostgreSQL for best performance

### 2. Security
- **Never hardcode credentials** in scripts
- **Use environment variables:**
  ```python
  import os
  password = os.getenv('DB_PASSWORD')
  ```
- **Secure email passwords** with OS credential manager
- **Encrypt sensitive configuration files**

### 3. Performance
- **Run during off-peak hours** for production databases
- **Read-only access** recommended for analysis
- **Large databases:** May take 5-15 minutes for analysis
- **Network latency:** Consider local copies for remote databases

### 4. Documentation
- **Save all reports** in version-controlled repository
- **Track changes** over time (weekly/monthly analysis)
- **Document findings** alongside reports
- **Share with stakeholders** in PowerPoint format

### 5. Analysis Results
- **Review business insights** section carefully
- **Verify entity classifications** match actual use cases
- **Cross-reference relationships** with documentation
- **Identify data quality issues** during analysis

---

## Architecture Details

### Component Architecture

```
┌─────────────────────────────────────────────────────────┐
│         LegacySystemAnalyst (Orchestrator)              │
└─────────────────────────────────────────────────────────┘
           ↓         ↓         ↓         ↓
    ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌──────────┐
    │Database │ │Schema   │ │Report   │ │Email     │
    │Analyzer │ │Insight  │ │Generator│ │Sender    │
    └─────────┘ └─────────┘ └─────────┘ └──────────┘
           ↓
    ┌─────────────────────┐
    │ERDiagram Generator  │
    └─────────────────────┘
```

### Key Classes

1. **DatabaseConnectionConfig**
   - Manages database connection strings
   - Supports 4 RDBMS types
   - Validates parameters

2. **DatabaseAnalyzer**
   - Connects to database
   - Reverse engineers schema
   - Extracts relationships
   - Generates business insights

3. **BankingDataModel**
   - Banking domain knowledge
   - Entity type patterns
   - Business metric definitions

4. **ERDiagramGenerator**
   - Creates visual ER diagrams
   - Uses matplotlib for rendering
   - Professional styling

5. **PowerPointReportGenerator**
   - Multi-slide presentations
   - Rich formatting and styling
   - Automatic content generation

6. **EmailReportSender**
   - SMTP integration (Gmail)
   - Secure attachment handling
   - Professional templates

7. **LegacySystemAnalyst**
   - Main orchestrator
   - Coordinates all components
   - Manages workflow

### Data Flow

```
1. Configure → 2. Connect → 3. Analyze → 4. Generate
   ↓              ↓              ↓            ↓
Database      Connection    Schema Info   ER Diagram
Params        Established   Extracted     Generated
   ↓              ↓              ↓            ↓
                              5. Report → 6. Email
                                 ↓          ↓
                              PowerPoint  Delivered
```

---

## Advanced Configuration

### Custom Analysis Paths
```python
# Define custom output directories
import os
output_dir = os.path.join(os.getcwd(), 'analysis_output')
os.makedirs(output_dir, exist_ok=True)

# Generate with custom paths
diagram_path = os.path.join(output_dir, 'er_diagram.png')
report_path = os.path.join(output_dir, 'analysis_report.pptx')
```

### Multiple Database Analysis
```python
# Analyze multiple databases sequentially
databases = [
    {'type': 'sqlite', 'path': 'banking.db'},
    {'type': 'mysql', 'host': 'server1', 'db': 'finance'},
    {'type': 'postgresql', 'host': 'server2', 'db': 'operations'}
]

for db in databases:
    # Configure and run analysis
    analyst = LegacySystemAnalyst(db['type'], db)
    result = analyst.run_analysis()
```

### Batch Email Distribution
```python
# Send report to multiple recipients
recipients = [
    'manager@accenture.com',
    'architect@accenture.com',
    'operations@accenture.com'
]

for recipient in recipients:
    analyst.send_report(recipient)
```

---

## Contact & Support

**For questions or issues:**
- Email: suchitra.sahoo@accenture.com
- For colleague sharing: jeetu.rawal@accenture.com
- Documentation: AGENT_INSTRUCTIONS.md

**Version Information:**
- Agent Version: 1.0
- Created: April 23, 2026
- Last Updated: April 23, 2026
- Python Version: 3.8+

---

## Appendix: SQL Queries Used

The agent uses SQLAlchemy to extract metadata without executing raw SQL. SQLAlchemy abstracts database-specific queries:

### Tables
```python
inspector.get_table_names()
```

### Columns
```python
inspector.get_columns(table_name)
```

### Primary Keys
```python
inspector.get_pk_constraint(table_name)
```

### Foreign Keys
```python
inspector.get_foreign_keys(table_name)
```

### Indexes
```python
inspector.get_indexes(table_name)
```

### Row Counts
```python
# Database-specific, handled automatically
SELECT COUNT(*) FROM {table_name}
```

---

## License & Disclaimer

This tool is provided as-is for database analysis purposes. The user is responsible for:
- Ensuring proper database access permissions
- Protecting sensitive information in reports
- Securing email communications
- Complying with organizational data policies

For enterprise use, consider:
- Implementing additional security controls
- Archiving reports in secure repositories
- Encrypting sensitive database connections
- Auditing analysis activities

---

**End of Instructions Document**

Generated by: GitHub Copilot
Date: April 23, 2026
