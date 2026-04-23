# LegacySystem_Analyst - AI Agent for Banking Database Analysis

> An intelligent AI-powered agent for reverse-engineering, analyzing, and documenting complex banking database architectures.

## 🎯 Quick Start

### Prerequisites
- Python 3.8 or higher
- SQLite, MySQL, PostgreSQL, or SQL Server database
- 50MB disk space for reports and diagrams

### Installation

1. **Clone/Download the project**
   ```bash
   # Navigate to the project directory
   cd LegacySystem_DataAnalyst
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure database connection**
   Edit `config.json`:
   ```json
   {
     "database": {
       "type": "sqlite",
       "sqlite": {
         "database_path": "/path/to/banking.db"
       }
     }
   }
   ```

4. **Run the agent**
   ```bash
   python run_analyst.py
   ```

   Or with custom config:
   ```bash
   python run_analyst.py --config myconfig.json
   ```

---

## 📊 Features

### ✨ Intelligent Schema Analysis
- **Automatic Discovery** - Finds all tables, columns, constraints
- **Relationship Detection** - Identifies foreign key relationships
- **Entity Classification** - Recognizes business entities (Customer, Account, Loan, etc.)
- **Business Logic Insights** - Understands banking domain patterns

### 📈 Professional Documentation
- **ER Diagrams** - Visual entity-relationship diagrams with relationships
- **PowerPoint Reports** - Multi-slide professional presentations
- **Complete Data Model** - Full schema documentation with descriptions
- **Statistical Analysis** - Row counts, column metadata, performance metrics

### 🔌 Multi-Database Support
- **SQLite** - Local file-based database
- **MySQL** - Open-source relational database
- **PostgreSQL** - Enterprise-grade database
- **SQL Server** - Microsoft enterprise database

### 📧 Distribution Features
- **Email Integration** - Send reports to stakeholders (Gmail)
- **Colleague Sharing** - Forward analysis to team members
- **Secure Handling** - Professional email templates

---

## 📁 Project Structure

```
LegacySystem_DataAnalyst/
├── legacy_system_analyst_agent.py       # Main agent implementation
├── config_manager.py                     # Configuration management
├── run_analyst.py                        # Orchestration script
├── test_agent.py                         # Component tests
├── config.json                           # Configuration file
├── requirements.txt                      # Python dependencies
├── AGENT_INSTRUCTIONS.md                 # Detailed user guide
├── README.md                             # This file
├── banking.db                            # SQLite database
├── er_diagram.png                        # Generated ER diagram
└── Database_Analysis_Report.pptx         # Generated report
```

---

## 🚀 Usage Examples

### Basic Analysis
```python
from legacy_system_analyst_agent import LegacySystemAnalyst

# Configure
analyst = LegacySystemAnalyst(
    'sqlite',
    {'database_path': 'banking.db'},
    email_config={'enabled': False}
)

# Run
result = analyst.run_analysis()
print(f"Report: {result['report_path']}")
print(f"Diagram: {result['diagram_path']}")
```

### With Email Distribution
```python
analyst = LegacySystemAnalyst(
    'sqlite',
    {'database_path': 'banking.db'},
    email_config={
        'sender_email': 'your@gmail.com',
        'password': 'your-app-password'
    }
)

result = analyst.run_analysis()
analyst.send_report('colleague@accenture.com')
```

### Command Line
```bash
# Standard analysis
python run_analyst.py

# With custom database path
python run_analyst.py --db-path ./banking.db

# Enable email
python run_analyst.py --email-enabled --email-password "xxxx xxxx xxxx xxxx"

# Custom recipients
python run_analyst.py --email-recipients user1@company.com,user2@company.com
```

---

## 📋 Configuration Guide

### config.json Structure

```json
{
  "database": {
    "type": "sqlite|mysql|postgresql|mssql",
    "sqlite": { "database_path": "..." },
    "mysql": { "host": "...", "user": "...", "password": "..." },
    "postgresql": { "host": "...", "user": "...", "password": "..." },
    "mssql": { "host": "...", "user": "...", "password": "..." }
  },
  "email": {
    "enabled": true|false,
    "sender_email": "your@gmail.com",
    "password": "app-password-16-chars",
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587
  },
  "recipients": {
    "primary": "primary@accenture.com",
    "secondary": "secondary@accenture.com"
  },
  "output": {
    "report_filename": "Database_Analysis_Report.pptx",
    "diagram_filename": "er_diagram.png",
    "output_directory": "./"
  },
  "analysis": {
    "include_row_counts": true,
    "include_business_insights": true,
    "generate_er_diagram": true,
    "generate_powerpoint": true
  }
}
```

### Gmail App Password Setup
1. Go to: https://myaccount.google.com/apppasswords
2. Select "Mail" and "Windows Computer"
3. Generate 16-character password
4. Update `config.json` with the password

---

## 📊 Output Artifacts

### 1. ER Diagram (PNG)
- High-resolution visual representation
- Shows all tables and relationships
- Color-coded entities
- Professional formatting

### 2. PowerPoint Report
**Slide Structure:**
- Title & Executive Summary
- Database Overview
- ER Diagram (visual)
- Table Documentation
- Foreign Key Relationships
- Business Logic Insights
- Statistical Analysis
- Recommendations
- Conclusion

### 3. Analysis Data (Internal)
- JSON schema information
- Relationship mappings
- Business insights
- Statistical metrics

---

## 🔧 Advanced Configuration

### Environment Variables
Instead of config.json, use environment variables:

```bash
export DB_TYPE=sqlite
export DB_PATH=/path/to/banking.db
export EMAIL_ENABLED=true
export EMAIL_SENDER=your@gmail.com
export EMAIL_PASSWORD=xxxx
export EMAIL_PRIMARY=recipient@accenture.com
```

### Custom Analysis Paths
```python
import os
output_dir = 'reports/'
os.makedirs(output_dir, exist_ok=True)

diagram_path = f'{output_dir}er_diagram.png'
report_path = f'{output_dir}analysis.pptx'
```

### Batch Database Analysis
```python
databases = [
    {'type': 'sqlite', 'path': 'banking.db'},
    {'type': 'mysql', 'host': 'server1', 'db': 'banking'},
]

for db in databases:
    analyst = LegacySystemAnalyst(db['type'], db)
    analyst.run_analysis()
```

---

## 🐛 Troubleshooting

### "Database connection failed"
```
✓ Check database file exists (SQLite)
✓ Verify server is running (MySQL/PostgreSQL)
✓ Validate credentials
✓ Check firewall/network access
```

### "Module not found"
```bash
pip install -r requirements.txt
```

### "Email sending failed"
```
✓ Use Gmail App Password (16 chars with spaces)
✓ Enable "Less secure apps" if not using app password
✓ Check internet connection
✓ Verify SMTP settings (smtp.gmail.com:587)
```

### "ER diagram not generated"
```
✓ Ensure matplotlib installed: pip install matplotlib
✓ Check disk space for PNG generation
✓ Verify write permissions in output directory
```

---

## 📧 Sharing with Colleagues

### Method 1: Direct File Share
1. Archive the project:
   ```bash
   zip -r LegacySystem_Analyst.zip LegacySystem_DataAnalyst/
   ```
2. Send via email or file sharing service
3. Colleague extracts and installs dependencies

### Method 2: Configuration Template
Send colleague the following template email:

```
Subject: LegacySystem_Analyst Agent - Ready to Use

Hi [Colleague],

I'm sharing the LegacySystem_Analyst AI Agent for database analysis.

Quick Setup:
1. Install Python 3.8+
2. Clone/extract the project
3. Run: pip install -r requirements.txt
4. Edit config.json with your database details
5. Run: python run_analyst.py

The agent will:
✓ Analyze your database schema
✓ Generate professional ER diagrams
✓ Create PowerPoint reports
✓ Send reports via email

For full instructions, see: AGENT_INSTRUCTIONS.md

Questions? Contact: suchitra.sahoo@accenture.com

Best regards,
Suchitra Sahoo
```

### Method 3: Access Controlled Repository
1. Set up Git repository (GitHub/GitLab/Azure DevOps)
2. Add colleague as collaborator
3. Share repository link
4. Colleague clones and uses

---

## 📚 Documentation

For detailed information, see:
- **AGENT_INSTRUCTIONS.md** - Complete user guide
- **config.json** - Configuration reference
- **test_agent.py** - Component testing

---

## 🏗️ Architecture

### Component Design
```
LegacySystemAnalyst (Orchestrator)
├── DatabaseAnalyzer (Schema extraction)
├── BankingDataModel (Domain knowledge)
├── ERDiagramGenerator (Visual diagrams)
├── PowerPointReportGenerator (Documentation)
└── EmailReportSender (Distribution)
```

### Data Flow
```
Configuration
    ↓
Database Connection
    ↓
Schema Analysis
    ↓
ER Diagram Generation
    ↓
PowerPoint Report Creation
    ↓
Email Distribution
    ↓
Completion
```

---

## 🔐 Security Considerations

### Best Practices
1. **Never commit passwords** to version control
2. **Use environment variables** for sensitive data
3. **Store credentials** in secure vaults
4. **Use app-specific passwords** for Gmail
5. **Limit database permissions** (read-only access)
6. **Encrypt sensitive reports** before sharing

### Data Protection
- Reports contain schema information only
- No actual data extracted from database
- Secure email transmission (SMTP TLS)
- Local file storage with access control

---

## 📦 Dependencies

| Package | Purpose | Version |
|---------|---------|---------|
| sqlalchemy | Database connectivity | 2.0+ |
| python-pptx | PowerPoint generation | 0.6+ |
| matplotlib | Diagram generation | 3.5+ |
| psycopg2-binary | PostgreSQL support | 2.9+ |
| pymysql | MySQL support | 1.0+ |

---

## 🎓 Learning Resources

### Database Concepts
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Database Normalization](https://en.wikipedia.org/wiki/Database_normalization)
- [ER Diagrams](https://www.lucidchart.com/pages/er-diagrams)

### Banking Domain
- Financial system architecture
- Account and transaction processing
- Loan origination and management
- KYC and compliance requirements

---

## 📞 Support & Contact

**For questions or issues:**
- Email: suchitra.sahoo@accenture.com
- Colleague: jeetu.rawal@accenture.com
- Documentation: AGENT_INSTRUCTIONS.md

**Version Information:**
- Agent Version: 1.0
- Release Date: April 23, 2026
- Python: 3.8+
- Status: Production Ready ✓

---

## 📄 License

This agent is provided for authorized Accenture use only.
Unauthorized distribution or modification is not permitted.

---

## 🙏 Credits

**Developed by:** GitHub Copilot  
**For:** Suchitra Sahoo, Accenture  
**Purpose:** Banking Database Analysis & Documentation  

---

## 📋 Changelog

### Version 1.0 (April 23, 2026)
- ✅ Initial release
- ✅ Multi-RDBMS support
- ✅ ER diagram generation
- ✅ PowerPoint report generation
- ✅ Email distribution
- ✅ Configuration management
- ✅ Comprehensive testing
- ✅ Full documentation

---

**Last Updated:** April 23, 2026  
**Status:** ✓ Production Ready

