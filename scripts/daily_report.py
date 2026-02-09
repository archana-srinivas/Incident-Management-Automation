import mysql.connector
from datetime import datetime

def generate_daily_report():
    """
    Generate a daily incident management report
    """
    print("=" * 60)
    print("📊 DAILY INCIDENT MANAGEMENT REPORT")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='incident_user',
            password='Igotthejob@1',
            database='incident_management'
        )
        
        cursor = connection.cursor(dictionary=True)
        
        # 1. Overall Statistics
        print("\n📈 OVERALL STATISTICS")
        print("-" * 60)
        
        cursor.execute("SELECT COUNT(*) as total FROM incidents")
        total = cursor.fetchone()['total']
        print(f"Total Incidents: {total}")
        
        cursor.execute("SELECT COUNT(*) as open_count FROM incidents WHERE state != 'Closed'")
        open_count = cursor.fetchone()['open_count']
        print(f"Open Incidents: {open_count} ({open_count/total*100:.1f}%)")
        
        cursor.execute("SELECT COUNT(*) as closed FROM incidents WHERE state = 'Closed'")
        closed = cursor.fetchone()['closed']
        print(f"Closed Incidents: {closed} ({closed/total*100:.1f}%)")
        
        # 2. Critical Incidents Still Open
        print("\n🚨 CRITICAL INCIDENTS (OPEN)")
        print("-" * 60)
        
        cursor.execute("""
            SELECT number, short_description, category, state
            FROM incidents 
            WHERE priority = '1 - Critical' AND state != 'Closed'
            ORDER BY opened
            LIMIT 10
        """)
        
        critical_incidents = cursor.fetchall()
        if critical_incidents:
            for inc in critical_incidents:
                print(f"  {inc['number']}: {inc['short_description'][:45]}")
                print(f"    Category: {inc['category']:25} State: {inc['state']}")
        else:
            print("  ✅ No critical incidents open!")
        
        # 3. Incidents by Category
        print("\n📂 INCIDENTS BY CATEGORY")
        print("-" * 60)
        
        cursor.execute("""
            SELECT category, 
                   COUNT(*) as total,
                   SUM(CASE WHEN state != 'Closed' THEN 1 ELSE 0 END) as open_count
            FROM incidents 
            GROUP BY category 
            ORDER BY total DESC
        """)
        
        for row in cursor.fetchall():
            cat = row['category'] if row['category'] else '(Uncategorized)'
            print(f"  {cat:30} Total: {row['total']:3}  Open: {row['open_count']:3}")
        
        # 4. Incidents by Priority
        print("\n🎯 INCIDENTS BY PRIORITY")
        print("-" * 60)
        
        cursor.execute("""
            SELECT priority, 
                   COUNT(*) as total,
                   SUM(CASE WHEN state != 'Closed' THEN 1 ELSE 0 END) as open_count
            FROM incidents 
            GROUP BY priority 
            ORDER BY priority
        """)
        
        for row in cursor.fetchall():
            print(f"  {row['priority']:15} Total: {row['total']:3}  Open: {row['open_count']:3}")
        
        # 5. Platform, Connectivity, Entitlement Issues
        print("\n🎯 KEY ISSUE AREAS (Project Focus)")
        print("-" * 60)
        
        cursor.execute("""
            SELECT 
                CASE 
                    WHEN category LIKE 'Platform%' THEN 'Platform Issues'
                    WHEN category LIKE 'Connectivity%' THEN 'Connectivity Issues'
                    WHEN category LIKE 'Entitlement%' THEN 'Entitlement Issues'
                    ELSE 'Other'
                END as issue_area,
                COUNT(*) as total,
                SUM(CASE WHEN state != 'Closed' THEN 1 ELSE 0 END) as open_count
            FROM incidents
            GROUP BY issue_area
            ORDER BY total DESC
        """)
        
        for row in cursor.fetchall():
            if row['issue_area'] != 'Other':
                print(f"  {row['issue_area']:25} Total: {row['total']:3}  Open: {row['open_count']:3}")
        
        # 6. Recommendations
        print("\n💡 RECOMMENDATIONS")
        print("-" * 60)
        
        cursor.execute("""
            SELECT COUNT(*) as count 
            FROM incidents 
            WHERE priority = '1 - Critical' AND state != 'Closed'
        """)
        critical_open = cursor.fetchone()['count']
        
        if critical_open > 10:
            print(f"  ⚠️  HIGH: {critical_open} critical incidents open - immediate attention needed!")
        elif critical_open > 5:
            print(f"  ⚠️  MEDIUM: {critical_open} critical incidents open - review prioritization")
        else:
            print(f"  ✅ GOOD: Only {critical_open} critical incidents open")
        
        cursor.execute("""
            SELECT category, COUNT(*) as count
            FROM incidents
            WHERE state != 'Closed'
            GROUP BY category
            ORDER BY count DESC
            LIMIT 1
        """)
        
        top_category = cursor.fetchone()
        if top_category and top_category['count'] > 5:
            print(f"  📌 Focus on: '{top_category['category']}' has {top_category['count']} open incidents")
        
        print("\n" + "=" * 60)
        print("End of Report")
        print("=" * 60)
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    generate_daily_report()