import streamlit as st
import pandas as pd 
import pymysql
from sqlalchemy import create_engine
import duckdb


# Try local MySQL first; fall back to CSV + DuckDB on Streamlit Cloud
use_mysql = False
try:
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='Aishwaryaraghul0514',
        port=3306,
        database='earth_database',
        connect_timeout=2
    )
    cursor = connection.cursor()
    engine = create_engine("mysql+pymysql://root:Aishwaryaraghul0514@localhost:3306/earth_database")
    use_mysql = True
except Exception:
    @st.cache_data
    def load_data():
        df = pd.read_csv("cleaned_earthquake_data.csv.zip")
        if "time" in df.columns:
            df["time"] = pd.to_datetime(df["time"], errors="coerce")
        return df

    earth_data = load_data()


# Magnitude & Depth
### 1. Top 10 strongest earthquake.
query1 = """
SELECT *
FROM earth_data
WHERE mag IS NOT NULL
ORDER BY mag DESC
LIMIT 10;
"""

### 2. Top 10 deepest earthquakes.
query2 = """
SELECT *
FROM earth_data
WHERE depth_km IS NOT NULL
ORDER BY depth_km DESC
LIMIT 10;
"""

### 3. Shallow earthquakes < 50 km and mag > 7.5.
query3 = """
SELECT *
FROM earth_data
WHERE depth_km < 50 AND mag > 7.5;
"""

### 4. Average depth per continent.
query4 = """
SELECT
    continent,
    ROUND(AVG(depth_km), 2) AS average_depth_km
FROM earth_data
WHERE continent IS NOT NULL
  AND depth_km IS NOT NULL
GROUP BY continent
ORDER BY average_depth_km DESC;
"""

### 5. Average magnitude per magnitude type.
query5 = """
SELECT
    magType,
    ROUND(AVG(mag), 2) AS average_magnitude,
    COUNT(*) AS earthquake_count
FROM earth_data
WHERE magType IS NOT NULL
  AND mag IS NOT NULL
GROUP BY magType
ORDER BY average_magnitude DESC;
"""

# Time Analysis
### 6. Year with most earthquakes.
query6 = """
SELECT
    YEAR(time) AS earthquake_year,
    COUNT(*) AS earthquake_count
FROM earth_data
WHERE time IS NOT NULL
GROUP BY YEAR(time)
ORDER BY earthquake_count DESC
LIMIT 1;
"""

### 7. Month with highest number of earthquakes.
query7 = """
SELECT
    MONTH(time) AS month_number,
    MONTHNAME(time) AS month_name,
    COUNT(*) AS earthquake_count
FROM earth_data
WHERE time IS NOT NULL
GROUP BY MONTH(time), MONTHNAME(time)
ORDER BY earthquake_count DESC
LIMIT 1;
"""

### 8. Day of week with most earthquakes.
query8 = """
SELECT
    DAYOFWEEK(time) AS day_number,
    DAYNAME(time) AS day_name,
    COUNT(*) AS earthquake_count
FROM earth_data
WHERE time IS NOT NULL
GROUP BY DAYOFWEEK(time), DAYNAME(time)
ORDER BY earthquake_count DESC
LIMIT 1;
"""

### 9. Count of earthquakes per hour of day.
query9 = """
SELECT
    HOUR(time) AS hour_of_day,
    COUNT(*) AS earthquake_count
FROM earth_data
WHERE time IS NOT NULL
GROUP BY HOUR(time)
ORDER BY hour_of_day;
"""

### 10. Most active reporting network (net).
query10 = """
SELECT
    net,
    COUNT(*) AS earthquake_count
FROM earth_data
WHERE net IS NOT NULL
GROUP BY net
ORDER BY earthquake_count DESC;
"""

# Casualties & Economic Loss
### 11. Top 5 places with highest casualties.
query11 = """
SELECT place, casualties
FROM earth_data
WHERE casualties > 0
ORDER BY casualties DESC
LIMIT 5;
"""

### 12. Total estimated economic loss per continent.
query12 = """
SELECT
    continent,
    SUM(economic_loss) AS total_economic_loss
FROM earth_data
WHERE continent IS NOT NULL
  AND economic_loss IS NOT NULL
GROUP BY continent
ORDER BY total_economic_loss DESC;
"""

### 13. Average economic loss by alert level.
query13 = """
SELECT
    alert,
    ROUND(AVG(economic_loss), 2) AS avg_economic_loss,
    COUNT(*) AS count
FROM earth_data
WHERE alert IS NOT NULL
GROUP BY alert
ORDER BY avg_economic_loss DESC;
"""

# Event Type & Quality Metrics
### 14. Count of reviewed vs automatic earthquakes (status).
query14 = """
SELECT
    status,
    COUNT(*) AS earthquake_count
FROM earth_data
WHERE status IS NOT NULL
GROUP BY status
ORDER BY earthquake_count DESC;
"""

### 15. Count by earthquake type (type).
query15 = """
SELECT
    type,
    COUNT(*) AS earthquake_count
FROM earth_data
WHERE type IS NOT NULL
GROUP BY type
ORDER BY earthquake_count DESC;
"""

### 16. Number of earthquakes by data type (types).
query16 = """
SELECT
    types,
    COUNT(*) AS earthquake_count
FROM earth_data
WHERE types IS NOT NULL
GROUP BY types
ORDER BY earthquake_count DESC;
"""

### 17. Average RMS and gap per continent.
query17 = """
SELECT
    continent,
    ROUND(AVG(rms), 3) AS average_rms,
    ROUND(AVG(gap), 2) AS average_gap
FROM earth_data
WHERE continent IS NOT NULL
GROUP BY continent
ORDER BY average_rms DESC;
"""

### 18. Events with high station coverage (nst > threshold).
query18 = """
SELECT
    id,
    time,
    place,
    mag,
    nst
FROM earth_data
WHERE nst > 100
ORDER BY nst DESC;
"""

### 19. Number of tsunamis triggered per year.
query19 = """
SELECT
    YEAR(time) AS earthquake_year,
    COUNT(*) AS tsunami_count
FROM earth_data
WHERE tsunami = 1
  AND time IS NOT NULL
GROUP BY YEAR(time)
ORDER BY earthquake_year;
"""

### 20. Count earthquakes by alert levels (red, orange, etc.).
query20 = """
SELECT
    alert,
    COUNT(*) AS earthquake_count
FROM earth_data
WHERE alert IS NOT NULL
GROUP BY alert
ORDER BY earthquake_count DESC;
"""

# Tsunamis & Alerts, Seismic Pattern & Trends Analysis.
### 21. Find the top 5 countries with the highest average magnitude of earthquakes in the past 5 years  
query21 = """
SELECT
    place,
    AVG(mag) AS average_magnitude
FROM earth_data
WHERE place IS NOT NULL
  AND mag IS NOT NULL
  AND time >= CURRENT_DATE - INTERVAL '5' YEAR
GROUP BY place
ORDER BY average_magnitude DESC
LIMIT 5;
"""

### 22. Find countries that have experienced both shallow and deep earthquakes within the same month.
query22 = """
SELECT
    place,
    YEAR(time) AS year,
    MONTH(time) AS month,
    MIN(depth_km) AS minimum_depth,
    MAX(depth_km) AS maximum_depth
FROM earth_data
WHERE place IS NOT NULL
  AND depth_km IS NOT NULL
GROUP BY place, YEAR(time), MONTH(time)
HAVING MIN(depth_km) < 70
   AND MAX(depth_km) > 300
ORDER BY place, year, month;
"""

### 23. Compute the year-over-year growth rate in the total number of earthquakes globally.
query23 = """
WITH yearly_counts AS (
    SELECT
        YEAR(time) AS earthquake_year,
        COUNT(*) AS earthquake_count
    FROM earth_data
    WHERE time IS NOT NULL
    GROUP BY YEAR(time)
)
SELECT
    earthquake_year,
    earthquake_count,
    LAG(earthquake_count) OVER (
        ORDER BY earthquake_year
    ) AS previous_year_count,
    ROUND(
        (
            (earthquake_count -
             LAG(earthquake_count) OVER (ORDER BY earthquake_year)) * 1.0
            /
            NULLIF(
                LAG(earthquake_count) OVER (ORDER BY earthquake_year),
                0
            )
        ) * 100,
        2
    ) AS yoy_growth_percent
FROM yearly_counts
ORDER BY earthquake_year;
"""

### 24. List the 3 most seismically active regions by combining both frequency and average magnitude.
query24 = """
SELECT 
    place,
    COUNT(*) AS earthquake_frequency,
    AVG(mag) AS average_magnitude,
    ROUND(COUNT(*) * AVG(mag), 2) AS seismic_activity_score
FROM earth_data
WHERE place IS NOT NULL
  AND mag IS NOT NULL
GROUP BY place
ORDER BY seismic_activity_score DESC
LIMIT 3;
"""

# Depth, Location & Distance-Based Analysis.
### 25. For each country, calculate the average depth of earthquakes within ±5° latitude range of the equator.
query25 = """
SELECT
    place,
    AVG(depth_km) AS average_depth
FROM earth_data
WHERE place IS NOT NULL
  AND latitude BETWEEN -5 AND 5
  AND depth_km IS NOT NULL
GROUP BY place
ORDER BY average_depth DESC;
"""

### 26. Identify countries having the highest ratio of shallow to deep earthquakes.
query26 = """
SELECT 
    place,
    SUM(
        CASE 
            WHEN depth_km < 70 THEN 1
            ELSE 0
        END
    ) AS shallow_count,
    SUM(
        CASE 
            WHEN depth_km > 300 THEN 1
            ELSE 0
        END
    ) AS deep_count,
    ROUND(
        SUM(
            CASE 
                WHEN depth_km < 70 THEN 1
                ELSE 0
            END
        ) * 1.0
        /
        NULLIF(
            SUM(
                CASE 
                    WHEN depth_km > 300 THEN 1
                    ELSE 0
                END
            ),
            0
        ),
        2
    ) AS shallow_deep_ratio
FROM earth_data
WHERE place IS NOT NULL
GROUP BY place
HAVING SUM(CASE WHEN depth_km > 300 THEN 1 ELSE 0 END) > 0
ORDER BY shallow_deep_ratio DESC
LIMIT 10;
"""

### 27. Find the average magnitude difference between earthquakes with tsunami alerts and those without.
query27 = """
SELECT
    AVG(
        CASE
            WHEN tsunami = 1 THEN mag
        END
    ) AS avg_tsunami_magnitude,
    AVG(
        CASE
            WHEN tsunami = 0 THEN mag
        END
    ) AS avg_non_tsunami_magnitude,
    AVG(
        CASE
            WHEN tsunami = 1 THEN mag
        END
    )
    -
    AVG(
        CASE
            WHEN tsunami = 0 THEN mag
        END
    ) AS magnitude_difference
FROM earth_data
WHERE mag IS NOT NULL;
"""

### 28. Using the gap and rms columns, identify events with the lowest data reliability (highest average error margins).
query28 = """
SELECT
    id,
    time,
    place,
    mag,
    rms,
    gap,
    ROUND((rms + gap), 2) AS error_score
FROM earth_data
WHERE rms IS NOT NULL
  AND gap IS NOT NULL
ORDER BY error_score DESC
LIMIT 10;
"""

### 29. Find pairs of consecutive earthquakes (by time) that occurred within 50 km of each other and within 1 hour.
query29 = """
WITH ordered_quakes AS (
    SELECT
        id,
        time,
        place,
        latitude,
        longitude,
        LEAD(id) OVER (ORDER BY time) AS next_id,
        LEAD(time) OVER (ORDER BY time) AS next_time,
        LEAD(place) OVER (ORDER BY time) AS next_place,
        LEAD(latitude) OVER (ORDER BY time) AS next_lat,
        LEAD(longitude) OVER (ORDER BY time) AS next_lon
    FROM earth_data
    WHERE time IS NOT NULL
      AND latitude IS NOT NULL
      AND longitude IS NOT NULL
),
distances AS (
    SELECT
        id AS first_event_id,
        next_id AS second_event_id,
        place,
        time AS first_time,
        next_time AS second_time,
        DATE_DIFF('minute', time, next_time) AS minutes_apart,
        ROUND(
            6371 * ACOS(
                LEAST(1.0, GREATEST(-1.0,
                    COS(RADIANS(latitude)) * COS(RADIANS(next_lat)) *
                    COS(RADIANS(next_lon) - RADIANS(longitude)) +
                    SIN(RADIANS(latitude)) * SIN(RADIANS(next_lat))
                ))
            ), 2
        ) AS distance_km
    FROM ordered_quakes
    WHERE next_time IS NOT NULL
      AND DATE_DIFF('second', time, next_time) BETWEEN 0 AND 3600
)
SELECT *
FROM distances
WHERE distance_km <= 50
ORDER BY first_time;
"""

### 30. Determine the regions with the highest frequency of deep-focus earthquakes (depth > 300 km).
query30 = """
SELECT
    place,
    COUNT(*) AS deep_earthquake_count,
    AVG(depth_km) AS average_depth
FROM earth_data
WHERE depth_km > 300
  AND place IS NOT NULL
GROUP BY place
ORDER BY deep_earthquake_count DESC
LIMIT 10;
"""

queries = {
    "1. Top 10 strongest earthquakes": query1,
    "2. Top 10 deepest earthquakes": query2,
    "3. Shallow earthquakes < 50 km and mag > 7.5": query3,
    "4. Average depth per continent": query4,
    "5. Average magnitude per magnitude type": query5,
    "6. Year with most earthquakes": query6,
    "7. Month with highest number of earthquakes": query7,
    "8. Day of week with most earthquakes": query8,
    "9. Count of earthquakes per hour of day": query9,
    "10. Most active reporting network (net)": query10,
    "11. Top 5 places with highest casualties": query11,
    "12. Total estimated economic loss per continent": query12,
    "13. Average economic loss by alert level": query13,
    "14. Count of reviewed vs automatic earthquakes (status)": query14,
    "15. Count by earthquake type (type)": query15,
    "16. Number of earthquakes by data type (types)": query16,
    "17. Average RMS and gap per continent": query17,
    "18. Events with high station coverage (nst > threshold)": query18,
    "19. Number of tsunamis triggered per year": query19,
    "20. Count earthquakes by alert levels (red, orange, etc.)": query20,
    "21. Top 5 countries with highest average magnitude in past 5 years": query21,
    "22. Countries with both shallow and deep earthquakes in same month": query22,
    "23. Year-over-year growth rate in total earthquakes globally": query23,
    "24. Top 3 most seismically active regions (frequency & avg magnitude)": query24,
    "25. Average depth of earthquakes within ±5° latitude of equator": query25,
    "26. Countries with highest ratio of shallow to deep earthquakes": query26,
    "27. Average magnitude difference: tsunami alerts vs without": query27,
    "28. Events with lowest data reliability (gap and rms)": query28,
    "29. Consecutive earthquakes within 50 km and 1 hour": query29,
    "30. Regions with highest frequency of deep-focus earthquakes (> 300 km)": query30,
}

# ------------------------
# Streamlit UI
# ------------------------
st.title("🌍 Earthquake Data Analysis Dashboard")
st.write("Select any problem statement (1-30) to run the corresponding SQL query.")

# Dropdown
task = st.selectbox("Choose Task Number", list(queries.keys()))

# Run button
if st.button("Run Query"):
    query = queries[task]
    if use_mysql:
        df = pd.read_sql(query, engine)
    else:
        df = duckdb.query(query).to_df()

    st.subheader(f"Results for: {task}")
    st.dataframe(df, use_container_width=True)