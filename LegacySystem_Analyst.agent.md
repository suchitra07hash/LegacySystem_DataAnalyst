# LegacySystem_Analyst Agent Specification

## Agent Identity
- **Name:** LegacySystem_Analyst
- **Version:** 1.0
- **Status:** Production Ready
- **Created:** April 23, 2026
- **Creator:** GitHub Copilot
- **Owner:** Suchitra Sahoo (Accenture)

---

## Agent Purpose

An intelligent AI-powered agent for reverse-engineering, analyzing, and documenting complex banking database architectures. The agent automatically discovers database schemas, generates professional technical documentation, creates visual ER diagrams, and distributes reports to stakeholders.

---

## Primary Capabilities

### 1. Database Analysis & Reverse Engineering
- Multi-RDBMS support (SQLite, MySQL, PostgreSQL, SQL Server)
- Automatic schema discovery and analysis
- Primary/foreign key detection
- Relationship cardinality identification
- Entity classification and business logic recognition
- Row count and statistical analysis

### 2. Professional Report Generation
- PowerPoint presentations (10+ slides)
- High-resolution ER diagrams (PNG)
- Executive summaries
- Data model documentation
- Business insights and recommendations

### 3. Distribution & Collaboration
- Email integration (Gmail SMTP)
- Multi-recipient support
- Secure attachment handling
- Professional templates

---

## Target Domain
**Banking & Financial Services**
- Customer relationship management
- Account and product management
- Transaction processing
- Loan origination and management
- Branch operations

---

## Input Parameters

### Database Configuration
```json
{
  "db_type": "sqlite|mysql|postgresql|mssql",
  "db_params": {
    "database_path": "string",  // For SQLite
    "host": "string",           // For other databases
    "port": "integer",
    "user": "string",
    "password": "string",
    "database": "string"
  }
}
```

### Email Configuration (Optional)
```json
{
  "enabled": "boolean",
  "sender_email": "string",
  "password": "string",
  "smtp_server": "string",
  "smtp_port": "integer"
}
```

### Analysis Options
```json
{
  "include_row_counts": "boolean",
  "include_business_insights": "boolean",
  "generate_er_diagram": "boolean",
  "generate_powerpoint": "boolean"
}
```

---

## Output Artifacts

### Primary Outputs
1. **Database_Analysis_Report.pptx** - Professional PowerPoint report
   - Type: PPTX file
   - Size: ~400-500 KB
   - Slides: 10+
   - Content: Schema documentation, ER diagram, insights, recommendations

2. **er_diagram.png** - Entity-Relationship Diagram
   - Type: PNG image (300 DPI)
   - Size: ~450-500 KB
   - Dimensions: 3000x2400 pixels
   - Content: Tables, relationships, entity types, metadata

### Secondary Outputs
3. **analyst.log** - Execution log
   - Type: Text file
   - Content: Timestamped execution events

### Data Structure (Internal)
```python
{
  "database_type": "string",
  "analysis_timestamp": "ISO8601",
  "tables": [
    {
      "name": "string",
      "display_name": "string",
      "entity_type": "string",
      "columns": [...],
      "primary_keys": [],
      "foreign_keys": [],
      "indexes": []
    }
  ],
  "relationships": [
    {
      "from_table": "string",
      "from_column": "string",
      "to_table": "string",
      "to_column": "string",
      "relationship_type": "string",
      "cardinality": "string"
    }
  ],
  "statistics": {
    "total_tables": "integer",
    "total_columns": "integer",
    "total_relationships": "integer",
    "row_counts": {}
  },
  "business_logic_insights": {}
}
```

---

## Agent Components

### Core Classes

#### 1. DatabaseConnectionConfig
- **Purpose:** Database connection management
- **Responsibility:** Build connection strings, validate parameters
- **Supported Databases:** SQLite, MySQL, PostgreSQL, MSSQL

#### 2. DatabaseAnalyzer
- **Purpose:** Schema analysis and reverse engineering
- **Methods:**
  - `connect()` - Establish database connection
  - `analyze_schema()` - Extract complete schema information
  - `_analyze_table()` - Analyze individual table
  - `_extract_relationships()` - Map foreign keys
  - `_get_statistics()` - Gather metrics
  - `_generate_business_insights()` - Domain analysis

#### 3. BankingDataModel
- **Purpose:** Banking domain knowledge
- **Contains:** Entity patterns, relationship patterns, key metrics
- **Uses:** Identify entities and business logic

#### 4. ERDiagramGenerator
- **Purpose:** Visual ER diagram creation
- **Output:** High-resolution PNG image
- **Tool:** Matplotlib
- **Features:** Entity boxes, relationships, labels, legend

#### 5. PowerPointReportGenerator
- **Purpose:** Professional report creation
- **Output:** Multi-slide PPTX presentation
- **Tool:** python-pptx
- **Slides:** Title, summary, overview, diagram, tables, relationships, insights, stats, recommendations, conclusion

#### 6. EmailReportSender
- **Purpose:** Report distribution
- **Protocol:** SMTP (Gmail)
- **Features:** Multiple recipients, attachments, templates

#### 7. LegacySystemAnalyst
- **Purpose:** Orchestration and workflow management
- **Responsibilities:** Coordinate all components, manage execution flow

### Configuration Manager
- **Purpose:** Handle JSON and environment configuration
- **Features:** Load, validate, update configuration dynamically

---

## Workflow

```
Start
  ↓
Load Configuration
  ↓
Validate Parameters
  ↓
Connect to Database
  ↓
Analyze Schema
  ├─ Extract tables & columns
  ├─ Identify relationships
  ├─ Classify entities
  └─ Generate insights
  ↓
Generate ER Diagram
  ├─ Create visual representation
  ├─ Draw entities & relationships
  └─ Save PNG
  ↓
Generate PowerPoint Report
  ├─ Create slides
  ├─ Add content
  ├─ Insert diagram
  └─ Save PPTX
  ↓
[Optional] Send Email
  ├─ Attach report
  ├─ Add recipients
  └─ Send via SMTP
  ↓
Return Results & Summary
  ↓
End
```

---

## Execution Modes

### Mode 1: Standalone Script
```bash
python legacy_system_analyst_agent.py
```
- Uses default configuration
- Executes analysis
- Returns results

### Mode 2: Orchestration Script
```bash
python run_analyst.py [options]
```
- Command-line interface
- Custom parameters
- Logging and validation

### Mode 3: Programmatic API
```python
from legacy_system_analyst_agent import LegacySystemAnalyst
analyst = LegacySystemAnalyst(db_type, db_params, email_config)
result = analyst.run_analysis()
```
- Direct Python usage
- Custom workflows
- Advanced integration

### Mode 4: Configuration File
```bash
python run_analyst.py --config config.json
```
- JSON-based configuration
- Reusable settings
- Environment-based overrides

---

## Performance Characteristics

| Operation | Time | Notes |
|-----------|------|-------|
| Database connection | < 1 sec | Network dependent |
| Schema analysis | 2-5 sec | Table count dependent |
| ER diagram generation | 2-5 sec | Table count dependent |
| Report generation | 3-5 sec | Content dependent |
| Email sending | 5-10 sec | Network dependent |
| **Total** | **15-30 sec** | All operations |

---

## Resource Requirements

- **Python:** 3.8 or higher
- **Disk Space:** 50 MB (including dependencies)
- **Memory:** 200 MB (typical)
- **Network:** Required only for email distribution
- **Database Access:** Read-only recommended

---

## Supported Databases

| Database | Driver | Connection | Status |
|----------|--------|-----------|--------|
| SQLite | Built-in | File path | ✅ Fully supported |
| MySQL | pymysql | TCP/IP | ✅ Fully supported |
| PostgreSQL | psycopg2 | TCP/IP | ✅ Fully supported |
| SQL Server | pyodbc | TCP/IP | ✅ Fully supported |

---

## Error Handling

### Connection Errors
- Database unreachable
- Invalid credentials
- Network timeout
- Recovery: Retry with validated parameters

### Analysis Errors
- Empty database
- Malformed schema
- Missing metadata
- Recovery: Use defaults, continue analysis

### Generation Errors
- Disk space full
- Permission denied
- Insufficient memory
- Recovery: Fallback mode, report error

### Email Errors
- SMTP authentication failure
- Network timeout
- Invalid recipient
- Recovery: Log error, continue analysis

---

## Security Features

- **No data extraction** - Schema only, no actual data
- **Secure credentials** - Environment variables or encrypted config
- **TLS email** - SMTP with TLS encryption
- **Read-only database** - No write operations
- **Local execution** - No cloud dependencies

---

## Configuration Locations

1. **config.json** - Primary configuration file
2. **Environment variables** - Override config.json
3. **.env file** - Environment variable source
4. **Command-line arguments** - Override all

---

## Extensibility Points

### Custom Entity Classification
- Modify `BankingDataModel.BANKING_ENTITIES`
- Add domain-specific patterns

### Custom Report Templates
- Create new PowerPoint template
- Extend `PowerPointReportGenerator`

### Additional Database Drivers
- Add to `DatabaseConnectionConfig.SUPPORTED_DATABASES`
- Update SQLAlchemy connection string

### Custom Email Service
- Extend `EmailReportSender` class
- Implement alternative SMTP or API

---

## Logging & Monitoring

- **Log Level:** INFO (default)
- **Log Format:** Timestamp, Level, Message
- **Log Output:** Console + File (analyst.log)
- **Metrics:** Execution time, tables analyzed, errors encountered

---

## Quality Assurance

### Testing
- Unit tests: Component functionality
- Integration tests: Workflow execution
- Performance tests: Execution time
- Compatibility tests: Multiple databases

### Code Quality
- Type hints: ~80% coverage
- Docstrings: Complete
- Error handling: Comprehensive
- Code style: PEP 8 compliant

---

## Support & Maintenance

- **Version:** 1.0
- **Release Date:** April 23, 2026
- **Last Updated:** April 23, 2026
- **Maintenance:** As needed
- **Support Contact:** suchitra.sahoo@accenture.com

---

## Related Files

- `AGENT_INSTRUCTIONS.md` - User guide
- `.instructions.md` - System instructions
- `README.md` - Project overview
- `DEPLOYMENT_SUMMARY.md` - Deployment guide
- `config.json` - Configuration template
- `requirements.txt` - Dependencies

---

## Future Enhancements

- [ ] Database comparison tool
- [ ] Schema change tracking
- [ ] Performance metrics analysis
- [ ] Data quality assessment
- [ ] Web-based UI
- [ ] Scheduled analysis
- [ ] Multi-database reporting
- [ ] Advanced visualization

---

**Agent Specification Document**  
Version: 1.0  
Last Updated: April 23, 2026  
Status: Complete & Production Ready
