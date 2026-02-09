import pandas as pd
import mysql.connector
from mysql.connector import Error

# Read Excel file
print("Reading Excel file...")
df = pd.read_excel('incidents.xlsx')
print(f"Loaded {len(df)} incidents")
print(f"Columns: {list(df.columns)}")

# Fill NaN with empty strings
df = df.fillna('')

# Connect to MySQL
print("Connecting to MySQL...")
try:
    connection = mysql.connector.connect(
        host='localhost',
        user='incident_user',
        password='Igotthejob@1',
        database='incident_management'
    )
    
    if connection.is_connected():
        print("Connected to MySQL!")
        cursor = connection.cursor()
        
        # Drop and recreate table
        print("Recreating table...")
        cursor.execute("DROP TABLE IF EXISTS incidents")
        
        create_table = """
        CREATE TABLE incidents (
            id INT AUTO_INCREMENT PRIMARY KEY,
            number VARCHAR(50),
            opened VARCHAR(100),
            short_description TEXT,
            closed VARCHAR(100),
            state VARCHAR(50),
            priority VARCHAR(50),
            category VARCHAR(100),
            assigned_to VARCHAR(100),
            caller VARCHAR(100),
            configuration_item VARCHAR(100),
            impact VARCHAR(50),
            urgency VARCHAR(50)
        )
        """
        cursor.execute(create_table)
        print("Table created!")
        
        # Insert data row by row
        print("Inserting data...")
        inserted = 0
        
        for index, row in df.iterrows():
            try:
                # Convert row to list and replace NaN
                values = [str(val) if pd.notna(val) else '' for val in row]
                
                insert_query = """
                INSERT INTO incidents 
                (number, opened, short_description, closed, state, priority, 
                 category, assigned_to, caller, configuration_item, impact, urgency)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                
                cursor.execute(insert_query, values[:12])  # Only first 12 columns
                inserted += 1
                
            except Error as e:
                print(f"Error on row {index}: {e}")
                print(f"Values: {values}")
        
        connection.commit()
        print(f"✅ Successfully inserted {inserted} incidents!")
        
        cursor.close()
        connection.close()
        
except Error as e:
    print(f"❌ Error: {e}")