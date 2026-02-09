# Technology-Driven Incident Management & Automation

**End-to-end incident management system for electronic trading platforms using ServiceNow, SQL, Python, Excel, and Power BI**

![Project Status](https://img.shields.io/badge/Status-Complete-success)
![Python](https://img.shields.io/badge/Python-3.14-blue)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange)

---

## 📋 Project Overview

Developed an incident management and automation system to improve tracking, escalation, and resolution for electronic trading platforms. The project involved analyzing 67 historical incidents, implementing standardized categorization in ServiceNow, and creating automated monitoring and reporting tools.

### Key Objectives
- ✅ Implement incident categorization and severity mapping in ServiceNow
- ✅ Analyze incident data using SQL and Excel to identify recurring issues
- ✅ Automate incident categorization and monitoring using Python
- ✅ Create interactive dashboards for real-time incident tracking

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| **ServiceNow** | Incident tracking and categorization system |
| **MySQL** | Database for storing and querying incident data |
| **Python** | Automation scripts for categorization, reporting, and SLA monitoring |
| **Excel** | Data analysis and pivot tables |
| **Power BI** | Interactive dashboards and visualizations |
| **Pandas** | Data manipulation and analysis |
| **mysql-connector-python** | Database connectivity |

---

## 📊 Key Features

### 1. Standardized Incident Categorization
Created specialized categories for trading platform incidents:
- **Platform Issues** (Outage, Performance)
- **Connectivity Issues** (Network)
- **Entitlement Issues** (Access, Authentication)

### 2. Automated Scripts

#### `auto_categorize.py`
- Automatically categorizes incidents based on keyword analysis
- Successfully categorized 14 incidents
- Reduces manual categorization time by ~70%

#### `daily_report.py`
- Generates comprehensive daily incident reports
- Shows statistics by category, priority, and state
- Provides actionable recommendations

#### `sla_monitor.py`
- Monitors SLA compliance based on priority levels
- Identifies breached and at-risk incidents
- Defined SLA targets: P1 (1 day), P2 (3 days), P3 (7 days)

### 3. Data Analysis & Insights

**Key Findings:**
- 60% of incidents remain open (40 out of 67)
- 17 critical incidents are currently open (SLA breach)
- Top incident categories: Inquiry/Help (27), Software (12), Hardware (12)
- Platform, Connectivity, and Entitlement issues account for 16 incidents

---

## 📈 Analysis Results

### Incident Distribution by Category
| Category | Count | Percentage |
|----------|-------|------------|
| Inquiry / Help | 27 | 40% |
| Software | 12 | 18% |
| Hardware | 12 | 18% |
| Entitlement - Access | 6 | 9% |
| Network | 6 | 9% |
| Platform - Outage | 4 | 6% |

### Priority Distribution
| Priority | Total | Open | Closed |
|----------|-------|------|--------|
| 1 - Critical | 27 | 17 | 10 |
| 2 - High | 4 | 4 | 0 |
| 3 - Moderate | 12 | 7 | 5 |
| 4 - Low | 5 | 3 | 2 |
| 5 - Planning | 19 | 9 | 10 |

---

## 🚀 Getting Started

### Prerequisites
```bash
Python 3.x
MySQL 8.0+
Excel
Power BI Desktop (for dashboard)
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/incident-management-automation.git
cd incident-management-automation
```

2. **Install Python dependencies**
```bash
pip install mysql-connector-python pandas openpyxl
```

3. **Set up MySQL database**
```sql
CREATE DATABASE incident_management;
CREATE USER 'incident_user'@'localhost' IDENTIFIED BY 'incident123';
GRANT ALL PRIVILEGES ON incident_management.* TO 'incident_user'@'localhost';
```

4. **Load incident data**
```bash
python load_data.py
```

### Usage

**Run auto-categorization:**
```bash
python auto_categorize.py
```

**Generate daily report:**
```bash
python daily_report.py
```

**Monitor SLA breaches:**
```bash
python sla_monitor.py
```

---

## 📁 Project Structure
```
incident-management-automation/
│
├── README.md
├── PROJECT_SUMMARY.md
├── incidents.xlsx                    # Source data from ServiceNow
├── incidents_for_powerbi.csv         # Cleaned data for Power BI
│
├── scripts/
│   ├── load_data.py                  # Load data into MySQL
│   ├── auto_categorize.py            # Auto-categorization script
│   ├── daily_report.py               # Daily reporting script
│   ├── sla_monitor.py                # SLA monitoring script
│   └── export_for_powerbi.py         # Export data for Power BI
│
├── dashboards/
│   └── IncidentManagement_Dashboard.pbix
│
└── sql_queries/
    └── analysis_queries.sql          # SQL queries used for analysis
```

---

## 💡 Recommendations

Based on analysis, key recommendations include:

1. **Immediate Action Required:** 17 critical incidents are open beyond SLA
2. **Priority Review:** Too many incidents marked as "Critical" (27 total)
3. **Category Focus:** 
   - Inquiry/Help has 11 open incidents - consider FAQ/knowledge base
   - Platform outages need faster response protocols
4. **Process Improvement:** Implement automated escalation for P1 incidents

---

## 🎯 Future Enhancements

- [ ] Real-time ServiceNow API integration
- [ ] Machine learning for predictive incident categorization
- [ ] Automated email alerts for SLA breaches
- [ ] Historical trend analysis and forecasting
- [ ] Integration with Slack/Teams for notifications

---

