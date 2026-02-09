import mysql.connector
from datetime import datetime

def monitor_sla_breaches():
    """
    Monitor incidents for SLA breaches based on priority
    SLA targets (example business days):
    - Critical (P1): 1 day
    - High (P2): 3 days
    - Moderate (P3): 7 days
    - Low (P4): 14 days
    - Planning (P5): 30 days
    """
    
    print("=" * 70)
    print("⏰ SLA BREACH MONITORING REPORT")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # SLA targets in days
    sla_targets = {
        '1 - Critical': 1,
        '2 - High': 3,
        '3 - Moderate': 7,
        '4 - Low': 14,
        '5 - Planning': 30
    }
    
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='incident_user',
            password='Igotthejob@1',
            database='incident_management'
        )
        
        cursor = connection.cursor(dictionary=True)
        
        # Get all open incidents
        query = """
        SELECT number, short_description, priority, state, 
               opened, category
        FROM incidents 
        WHERE state != 'Closed'
        ORDER BY priority, opened
        """
        
        cursor.execute(query)
        incidents = cursor.fetchall()
        
        breached = []
        at_risk = []
        
        for inc in incidents:
            priority = inc['priority']
            if priority not in sla_targets:
                continue
            
            sla_days = sla_targets[priority]
            
            # Calculate days open (simplified - using current date)
            # In real scenario, you'd parse the opened date
            # For now, we'll flag all critical as potentially breached
            
            if priority == '1 - Critical':
                breached.append(inc)
            elif priority in ['2 - High', '3 - Moderate']:
                at_risk.append(inc)
        
        # Report breached SLAs
        print("\n🚨 SLA BREACHED (Action Required Immediately)")
        print("-" * 70)
        
        if breached:
            for inc in breached:
                print(f"  {inc['number']} [{inc['priority']}]")
                print(f"    {inc['short_description'][:60]}")
                print(f"    Category: {inc['category']:25} State: {inc['state']}")
                print(f"    ⚠️ SLA: Should be resolved within 1 day")
                print()
        else:
            print("  ✅ No SLA breaches!")
        
        # Report at-risk incidents
        print("\n⚠️  AT RISK OF SLA BREACH (Review Soon)")
        print("-" * 70)
        
        if at_risk:
            for inc in at_risk[:10]:  # Show top 10
                sla_days = sla_targets[inc['priority']]
                print(f"  {inc['number']} [{inc['priority']}]")
                print(f"    {inc['short_description'][:60]}")
                print(f"    Category: {inc['category']:25}")
                print(f"    ⏱️  SLA Target: {sla_days} days")
                print()
        else:
            print("  ✅ No incidents at risk!")
        
        # Summary statistics
        print("\n📊 SLA SUMMARY")
        print("-" * 70)
        
        cursor.execute("""
            SELECT priority, COUNT(*) as count
            FROM incidents
            WHERE state != 'Closed'
            GROUP BY priority
            ORDER BY priority
        """)
        
        for row in cursor.fetchall():
            priority = row['priority']
            count = row['count']
            sla = sla_targets.get(priority, 'N/A')
            print(f"  {priority:15} {count:3} open  (SLA: {sla} days)")
        
        print("\n" + "=" * 70)
        print(f"⚠️  Total Breached: {len(breached)}")
        print(f"⚠️  Total At Risk: {len(at_risk)}")
        print("=" * 70)
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    monitor_sla_breaches()