import mysql.connector
import pandas as pd

print("📊 Exporting data for Power BI...")

try:
    connection = mysql.connector.connect(
        host='localhost',
        user='incident_user',
        password='Igotthejob@1',
        database='incident_management'
    )
    
    # Query all incidents
    query = "SELECT * FROM incidents"
    df = pd.read_sql(query, connection)
    
    # Export to CSV
    df.to_csv('incidents_for_powerbi.csv', index=False)
    
    print(f"✅ Exported {len(df)} incidents to 'incidents_for_powerbi.csv'")
    print("📁 File location: C:\\Users\\archa\\IncidentManagement\\incidents_for_powerbi.csv")
    
    connection.close()
    
except Exception as e:
    print(f"❌ Error: {e}")