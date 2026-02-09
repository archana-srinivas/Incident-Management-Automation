-- =====================================================
-- INCIDENT MANAGEMENT ANALYSIS - SQL QUERIES
-- Database: incident_management
-- =====================================================

-- =====================================================
-- BASIC STATISTICS
-- =====================================================

-- Total incident count
SELECT COUNT(*) as total_incidents 
FROM incidents;

-- Open vs Closed distribution
SELECT 
    state,
    COUNT(*) as count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM incidents), 1) as percentage
FROM incidents
GROUP BY state
ORDER BY count DESC;

-- =====================================================
-- CATEGORY ANALYSIS
-- =====================================================

-- Incidents by category (descending order)
SELECT 
    category, 
    COUNT(*) as incident_count 
FROM incidents 
GROUP BY category 
ORDER BY incident_count DESC;

-- Category breakdown with open/closed split
SELECT 
    category,
    COUNT(*) as total,
    SUM(CASE WHEN state = 'Closed' THEN 1 ELSE 0 END) as closed,
    SUM(CASE WHEN state != 'Closed' THEN 1 ELSE 0 END) as open
FROM incidents
GROUP BY category
ORDER BY total DESC;

-- =====================================================
-- PRIORITY ANALYSIS
-- =====================================================

-- Incidents by priority
SELECT 
    priority, 
    COUNT(*) as incident_count 
FROM incidents 
GROUP BY priority 
ORDER BY priority;

-- Priority with open/closed breakdown
SELECT 
    priority,
    COUNT(*) as total,
    SUM(CASE WHEN state = 'Closed' THEN 1 ELSE 0 END) as closed,
    SUM(CASE WHEN state != 'Closed' THEN 1 ELSE 0 END) as open,
    ROUND(SUM(CASE WHEN state != 'Closed' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) as pct_open
FROM incidents
GROUP BY priority
ORDER BY priority;

-- =====================================================
-- CRITICAL INCIDENTS (SLA FOCUS)
-- =====================================================

-- All critical incidents still open
SELECT 
    number, 
    short_description, 
    category, 
    state,
    opened
FROM incidents 
WHERE priority = '1 - Critical' 
  AND state != 'Closed'
ORDER BY opened;

-- Count of critical incidents by state
SELECT 
    state,
    COUNT(*) as count
FROM incidents
WHERE priority = '1 - Critical'
GROUP BY state;

-- =====================================================
-- PLATFORM, CONNECTIVITY, ENTITLEMENT ANALYSIS
-- (Project Focus Areas)
-- =====================================================

-- Grouped by issue type
SELECT 
    CASE 
        WHEN category LIKE 'Platform%' THEN 'Platform Issues'
        WHEN category LIKE 'Connectivity%' THEN 'Connectivity Issues'
        WHEN category LIKE 'Entitlement%' THEN 'Entitlement Issues'
        ELSE category
    END as issue_type,
    COUNT(*) as count
FROM incidents
GROUP BY issue_type
ORDER BY count DESC;

-- Platform/Connectivity/Entitlement with open/closed split
SELECT 
    CASE 
        WHEN category LIKE 'Platform%' THEN 'Platform Issues'
        WHEN category LIKE 'Connectivity%' THEN 'Connectivity Issues'
        WHEN category LIKE 'Entitlement%' THEN 'Entitlement Issues'
        ELSE 'Other'
    END as issue_area,
    COUNT(*) as total,
    SUM(CASE WHEN state = 'Closed' THEN 1 ELSE 0 END) as closed,
    SUM(CASE WHEN state != 'Closed' THEN 1 ELSE 0 END) as open
FROM incidents
GROUP BY issue_area
ORDER BY total DESC;

-- Detailed list of Platform/Connectivity/Entitlement incidents
SELECT 
    number,
    category,
    short_description,
    priority,
    state
FROM incidents
WHERE category LIKE 'Platform%'
   OR category LIKE 'Connectivity%'
   OR category LIKE 'Entitlement%'
ORDER BY priority, category;

-- =====================================================
-- BACKLOG ANALYSIS
-- =====================================================

-- All open incidents (not closed)
SELECT 
    number,
    priority,
    category,
    short_description,
    state,
    opened
FROM incidents 
WHERE state != 'Closed'
ORDER BY priority, opened;

-- Open incidents by priority
SELECT 
    priority,
    COUNT(*) as open_count
FROM incidents
WHERE state != 'Closed'
GROUP BY priority
ORDER BY priority;

-- =====================================================
-- TOP ISSUES ANALYSIS
-- =====================================================

-- Top 10 most common short descriptions (potential recurring issues)
SELECT 
    short_description,
    COUNT(*) as occurrence_count
FROM incidents
GROUP BY short_description
HAVING COUNT(*) > 1
ORDER BY occurrence_count DESC
LIMIT 10;

-- Most common categories for open incidents
SELECT 
    category,
    COUNT(*) as open_count
FROM incidents
WHERE state != 'Closed'
GROUP BY category
ORDER BY open_count DESC;

-- =====================================================
-- SLA BREACH MONITORING QUERIES
-- =====================================================

-- Critical incidents (P1) - Should be resolved in 1 day
SELECT 
    number,
    short_description,
    category,
    state,
    opened
FROM incidents
WHERE priority = '1 - Critical'
  AND state != 'Closed';

-- High priority incidents (P2) - Should be resolved in 3 days
SELECT 
    number,
    short_description,
    category,
    state,
    opened
FROM incidents
WHERE priority = '2 - High'
  AND state != 'Closed';

-- =====================================================
-- UNCATEGORIZED/DATA QUALITY CHECKS
-- =====================================================

-- Incidents with blank/null categories
SELECT 
    number,
    short_description,
    priority,
    state
FROM incidents
WHERE category IS NULL 
   OR category = ''
   OR category = ' ';

-- Count of blank categories
SELECT COUNT(*) as blank_category_count
FROM incidents
WHERE category IS NULL OR category = '' OR category = ' ';

-- Incidents with blank priority
SELECT COUNT(*) as blank_priority_count
FROM incidents
WHERE priority IS NULL OR priority = '';

-- =====================================================
-- SUMMARY DASHBOARD QUERY
-- (Single query for executive overview)
-- =====================================================

SELECT 
    COUNT(*) as total_incidents,
    SUM(CASE WHEN state = 'Closed' THEN 1 ELSE 0 END) as closed_count,
    SUM(CASE WHEN state != 'Closed' THEN 1 ELSE 0 END) as open_count,
    SUM(CASE WHEN priority = '1 - Critical' AND state != 'Closed' THEN 1 ELSE 0 END) as critical_open,
    SUM(CASE WHEN category LIKE 'Platform%' THEN 1 ELSE 0 END) as platform_issues,
    SUM(CASE WHEN category LIKE 'Connectivity%' THEN 1 ELSE 0 END) as connectivity_issues,
    SUM(CASE WHEN category LIKE 'Entitlement%' THEN 1 ELSE 0 END) as entitlement_issues,
    ROUND(SUM(CASE WHEN state = 'Closed' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) as closure_rate
FROM incidents;

-- =====================================================
-- END OF QUERIES
-- =====================================================