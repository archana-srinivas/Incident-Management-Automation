import mysql.connector
import re

# Categorization rules based on keywords
def categorize_incident(description):
    """
    Automatically categorize incident based on description keywords
    """
    description = description.lower()
    
    # Platform issues
    if any(word in description for word in ['server down', 'server is down', 'application down', 
                                              'app is down', 'not accessible', 'outage']):
        return 'Platform - Outage'
    
    if any(word in description for word in ['slow', 'performance', 'lag']):
        return 'Platform - Performance'
    
    # Connectivity issues
    if any(word in description for word in ['vpn', 'connection', 'connect', 'network down', 
                                              'wireless', 'wifi', 'ethernet']):
        return 'Connectivity - Network'
    
    # Entitlement issues
    if any(word in description for word in ['access', 'permission', 'can\'t access', 
                                              'cannot access', 'unable to access', 'login', 
                                              'sign in', 'authentication']):
        return 'Entitlement - Access'
    
    if any(word in description for word in ['password', 'login failed', 'can\'t sign in', 
                                              'cannot sign in']):
        return 'Entitlement - Authentication'
    
    # Hardware issues
    if any(word in description for word in ['laptop', 'desktop', 'monitor', 'keyboard', 
                                              'mouse', 'printer', 'hardware', 'device']):
        return 'Hardware'
    
    # Database issues
    if any(word in description for word in ['database', 'db', 'sql', 'query']):
        return 'Database'
    
    # Software issues
    if any(word in description for word in ['software', 'application', 'app', 'program']):
        return 'Software'
    
    # Network issues
    if any(word in description for word in ['network', 'internet', 'ip address']):
        return 'Network'
    
    # Default
    return 'Inquiry / Help'


def auto_categorize_incidents():
    """
    Connect to MySQL and auto-categorize uncategorized incidents
    """
    print("🤖 Starting Auto-Categorization...")
    
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host='localhost',
            user='incident_user',
            password='Igotthejob@1',
            database='incident_management'
        )
        
        cursor = connection.cursor(dictionary=True)
        
        # Find incidents with blank or generic categories
        query = """
        SELECT id, number, short_description, category 
        FROM incidents 
        WHERE category = '' OR category = 'Inquiry / Help'
        """
        
        cursor.execute(query)
        incidents = cursor.fetchall()
        
        print(f"Found {len(incidents)} incidents to categorize")
        
        # Categorize each incident
        updated = 0
        for incident in incidents:
            new_category = categorize_incident(incident['short_description'])
            
            # Only update if category changed
            if new_category != incident['category']:
                update_query = """
                UPDATE incidents 
                SET category = %s 
                WHERE id = %s
                """
                cursor.execute(update_query, (new_category, incident['id']))
                print(f"✓ {incident['number']}: '{incident['short_description'][:50]}...' → {new_category}")
                updated += 1
        
        connection.commit()
        print(f"\n✅ Successfully categorized {updated} incidents!")
        
        # Show summary
        print("\n📊 Updated Category Distribution:")
        cursor.execute("""
            SELECT category, COUNT(*) as count 
            FROM incidents 
            GROUP BY category 
            ORDER BY count DESC
        """)
        
        for row in cursor.fetchall():
            print(f"  {row['category']:30} {row['count']:3} incidents")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    auto_categorize_incidents()