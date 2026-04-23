"""
Email Template for Sharing LegacySystem_Analyst Agent

Use this template to share the agent with colleagues.
"""

# ============================================================================
# EMAIL TEMPLATE 1: SHARING WITH COLLEAGUE (jeetu.rawal@accenture.com)
# ============================================================================

EMAIL_COLLEAGUE_TEMPLATE = """
Subject: LegacySystem_Analyst AI Agent - Banking Database Analysis Tool

Dear Jeetu,

I hope this email finds you well.

I'm sharing an intelligent AI Agent for analyzing and documenting complex banking 
database architectures. This tool automates the reverse-engineering of database 
schemas and generates professional technical documentation.

WHAT IS IT?
───────────
LegacySystem_Analyst is an automated analysis tool that:

  ✓ Connects to any RDBMS database (SQLite, MySQL, PostgreSQL, SQL Server)
  ✓ Reverse-engineers the complete database schema
  ✓ Identifies business logic and domain entities
  ✓ Generates professional Entity-Relationship (ER) diagrams
  ✓ Creates comprehensive PowerPoint reports
  ✓ Sends reports via email to stakeholders

KEY FEATURES
────────────
  • Multi-RDBMS Support - Works with any major database
  • Intelligent Analysis - Understands banking domain patterns
  • Professional Reports - Publication-ready PowerPoint slides
  • Automatic Distribution - Email reports directly to recipients
  • Configuration-Based - Simple JSON configuration file
  • Fully Tested - Component testing and error handling included

QUICK START
───────────
1. Download/Clone the project:
   Copy the LegacySystem_DataAnalyst folder to your machine

2. Install dependencies:
   cd LegacySystem_DataAnalyst
   pip install -r requirements.txt

3. Configure your database:
   Edit config.json with your database connection details

4. Run the agent:
   python run_analyst.py

5. Get your analysis:
   Report: Database_Analysis_Report.pptx
   Diagram: er_diagram.png

SAMPLE OUTPUT
─────────────
The agent generates:
  • Professional PowerPoint reports (10+ slides)
  • High-resolution ER diagrams
  • Complete data model documentation
  • Statistical analysis and metrics
  • Business insights and recommendations

SUPPORTED DATABASES
────────────────────
  • SQLite (local file)
  • MySQL / MariaDB
  • PostgreSQL
  • Microsoft SQL Server

FILE STRUCTURE
───────────────
LegacySystem_DataAnalyst/
  ├── legacy_system_analyst_agent.py    # Main agent
  ├── config_manager.py                 # Configuration handler
  ├── run_analyst.py                    # Orchestrator script
  ├── test_agent.py                     # Tests
  ├── config.json                       # Configuration file
  ├── requirements.txt                  # Dependencies
  ├── AGENT_INSTRUCTIONS.md             # Detailed user guide
  ├── README.md                         # Project overview
  └── banking.db                        # Sample database

DOCUMENTATION
───────────────
  • README.md - Quick overview and examples
  • AGENT_INSTRUCTIONS.md - Complete user guide with troubleshooting
  • config.json - Configuration reference
  • Built-in help: python run_analyst.py --help

EMAIL SETUP (Optional)
───────────────────────
To enable automatic report distribution via Gmail:

1. Generate Gmail App Password:
   https://myaccount.google.com/apppasswords

2. Update config.json:
   {
     "email": {
       "enabled": true,
       "sender_email": "your@gmail.com",
       "password": "your-16-char-app-password"
     }
   }

3. The agent will automatically send reports to:
   - Primary recipient: suchitra.sahoo@accenture.com
   - Secondary recipient: jeetu.rawal@accenture.com
   (You can customize in config.json)

EXAMPLE USAGE
──────────────
# Basic analysis
python run_analyst.py

# With custom database
python run_analyst.py --db-path ./my_database.db

# Enable email distribution
python run_analyst.py --email-enabled --email-password "xxxx xxxx xxxx xxxx"

# Custom recipients
python run_analyst.py --email-recipients john@company.com,jane@company.com

SYSTEM REQUIREMENTS
────────────────────
  • Python 3.8 or higher
  • 50MB disk space for reports
  • Internet connection (for email)
  • Database access (read-only recommended)

DEPENDENCIES
──────────────
The tool requires:
  • sqlalchemy (database abstraction)
  • python-pptx (PowerPoint generation)
  • matplotlib (diagram generation)
  • Database drivers (pymysql, psycopg2, etc.)

All are automatically installed via requirements.txt

BENEFITS
─────────
  ✓ Save days of manual documentation work
  ✓ Ensure accurate schema understanding
  ✓ Create professional technical documentation
  ✓ Share knowledge across teams
  ✓ Identify schema optimization opportunities
  ✓ Support database migration projects
  ✓ Enable better system architecture discussions

USE CASES
──────────
  • Legacy system analysis and documentation
  • Database migration planning
  • System architecture review
  • Technical knowledge transfer
  • Audit and compliance documentation
  • Team onboarding and training
  • System redesign planning

TROUBLESHOOTING
─────────────────
• "Database connection failed" - Check config.json database settings
• "ModuleNotFoundError" - Run: pip install -r requirements.txt
• "ER diagram not generated" - Ensure matplotlib is installed
• "Email sending failed" - Verify Gmail app password format

For detailed troubleshooting, see AGENT_INSTRUCTIONS.md

CONTACT & SUPPORT
──────────────────
Questions or issues?
  • Email: suchitra.sahoo@accenture.com
  • Technical Questions: jeetu.rawal@accenture.com

NEXT STEPS
───────────
1. Download the project folder
2. Read README.md for overview
3. Install dependencies
4. Configure your database in config.json
5. Run: python run_analyst.py
6. Review the generated PowerPoint report
7. Share your feedback!

Looking forward to your thoughts on this tool!

Best regards,
Suchitra Sahoo
Accenture

---
P.S. The agent is fully functional and production-ready. All code is well-tested 
and documented. Feel free to reach out if you have any questions!

---
Generated: April 23, 2026
Version: 1.0
Status: Production Ready ✓
"""


# ============================================================================
# EMAIL TEMPLATE 2: SENDING ANALYSIS REPORT
# ============================================================================

EMAIL_REPORT_TEMPLATE = """
Subject: Database Architecture Analysis Report - {database_name}

Dear Team,

Please find attached the Database Architecture Analysis Report generated by the 
LegacySystem_Analyst AI Agent.

REPORT CONTENTS
────────────────
This comprehensive report includes:

  📊 Executive Summary
     - Database overview and key statistics
     - Total tables, columns, and relationships
     - Identified business domains

  📈 Entity-Relationship Diagram
     - Visual representation of all tables
     - Foreign key relationships and cardinality
     - Entity classifications (Customer, Account, Loan, etc.)

  📋 Complete Data Model Documentation
     - Detailed table descriptions
     - Column definitions and data types
     - Primary and foreign key specifications
     - Index information

  🔗 Relationship Documentation
     - Foreign key mappings
     - Relationship cardinality (1:1, 1:N, etc.)
     - Dependency analysis

  💡 Business Logic Insights
     - Customer management structure
     - Account and transaction processing
     - Loan origination and management
     - Product management
     - Branch operations

  📊 Statistical Analysis
     - Row counts by table
     - Database metrics
     - Data volume analysis

  💬 Recommendations
     - Performance optimization suggestions
     - Schema improvement recommendations
     - Data governance best practices

KEY FINDINGS
─────────────
Database Type: {db_type}
Total Tables: {num_tables}
Total Columns: {num_columns}
Foreign Keys: {num_relationships}
Analysis Date: {analysis_date}

USAGE RECOMMENDATIONS
──────────────────────
1. Review the ER diagram for overall schema understanding
2. Reference the data model documentation for development
3. Use business logic insights for domain analysis
4. Consider recommendations for optimization

For questions or clarifications, please contact:
  • suchitra.sahoo@accenture.com
  • jeetu.rawal@accenture.com

Best regards,
LegacySystem_Analyst Agent
Accenture

---
Generated by: LegacySystem_Analyst AI Agent v1.0
Report Generated: {analysis_date}
"""


# ============================================================================
# EMAIL TEMPLATE 3: REQUEST FOR FEEDBACK
# ============================================================================

EMAIL_FEEDBACK_TEMPLATE = """
Subject: Feedback Requested - LegacySystem_Analyst Agent

Dear Team,

I'd like to get your feedback on the LegacySystem_Analyst AI Agent - a tool I've 
developed for automated database analysis and documentation.

WHAT WE'D LIKE TO KNOW
───────────────────────
  1. Is the generated report accurate and helpful?
  2. Are the ER diagrams clear and easy to understand?
  3. Are there missing insights or analysis areas?
  4. Would additional features be useful?
  5. How can we improve the documentation?

YOUR FEEDBACK MATTERS
──────────────────────
Your input will help us:
  ✓ Improve the analysis accuracy
  ✓ Add more valuable insights
  ✓ Enhance the report quality
  ✓ Better serve your needs

PLEASE SHARE
─────────────
If you have feedback or suggestions, please reply with:
  • What worked well
  • What could be improved
  • Feature requests or ideas
  • Any issues encountered

Thank you for helping us build a better tool!

Best regards,
Suchitra Sahoo
Accenture

---
P.S. Even small feedback is valuable and appreciated!
"""


if __name__ == '__main__':
    print("Email Templates for LegacySystem_Analyst Sharing")
    print("="*70)
    print("\nTemplate 1: Sharing with Colleague")
    print("-"*70)
    print(EMAIL_COLLEAGUE_TEMPLATE)
    print("\n\nTemplate 2: Sending Analysis Report")
    print("-"*70)
    print(EMAIL_REPORT_TEMPLATE)
    print("\n\nTemplate 3: Requesting Feedback")
    print("-"*70)
    print(EMAIL_FEEDBACK_TEMPLATE)
