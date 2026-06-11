print("QUERIES START 1")
import os
import pandas as pd

print("QUERIES START 2")

import sqlite3

print("QUERIES START 3")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "db", "jobs.db")

def get_connection():
    """Create a new SQLite connection with thread safety disabled."""
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def top_paying_roles(location=None, job_type=None):
    query = """
    SELECT
        job_title,
        ROUND(AVG(avg_salary), 2) AS avg_salary,
        COALESCE(GROUP_CONCAT(DISTINCT skills), '') AS skills,
        COUNT(*) AS demand
    FROM jobs
    WHERE experience_required <= 1
        AND job_title NOT LIKE '%senior%'
        AND job_title NOT LIKE '%lead%'
    """

    normalized_location = (location or '').strip().lower()
    normalized_job_type = (job_type or '').strip().lower()

    if normalized_job_type == 'remote':
        query += " AND job_type LIKE '%Remote%'"
    elif normalized_location and normalized_location not in ['all', 'any']:
        query += f" AND LOWER(location) LIKE '%{normalized_location}%'"

    if normalized_job_type and normalized_job_type != 'remote':
        query += f" AND LOWER(job_type) LIKE '%{normalized_job_type}%'"

    query += """
    GROUP BY job_title
    ORDER BY avg_salary DESC
    LIMIT 10;
    """

    df = pd.read_sql_query(query, get_connection())
    return df.to_dict(orient="records")

def demand_vs_salary():
    query = """
    SELECT 
        job_title,
        AVG(avg_salary) as avg_salary,
        COUNT(*) as demand
    FROM jobs
    WHERE experience_required <= 1
    GROUP BY job_title;
    """

    df = pd.read_sql_query(query, get_connection())
    return df.to_dict(orient="records")

def top_skills():
    query = """
    SELECT skills
    FROM jobs
    WHERE experience_required <= 1
    """

    df = pd.read_sql_query(query, get_connection())

    skills = (
        df["skills"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
        .str.lower()
    )

    return skills.value_counts().head(10).to_dict()

def high_demand_roles():
    query = """
    SELECT 
        job_title,
        AVG(avg_salary) as avg_salary,
        COUNT(*) as demand
    FROM jobs
    WHERE experience_required <= 1
    GROUP BY job_title
    HAVING COUNT(*) > 1
    ORDER BY demand DESC
    LIMIT 10;
    """

    df = pd.read_sql_query(query, get_connection())
    return df.to_dict(orient="records")

def dashboard_kpis():
    query = """
    SELECT
        COUNT(*) AS total_jobs,
        ROUND(AVG(avg_salary), 2) AS avg_salary
    FROM jobs;
    """

    df = pd.read_sql_query(query, get_connection())
    return df.iloc[0].to_dict()
    
    
def highest_paying_role():
    query = """
    SELECT 
        job_title,
        ROUND(AVG(avg_salary), 2) AS avg_salary
    FROM jobs
    WHERE experience_required <= 1
    GROUP BY job_title
    ORDER BY avg_salary DESC
    LIMIT 1;
    """

    df = pd.read_sql_query(query, get_connection())
    return df.iloc[0].to_dict() if not df.empty else None

def most_demanded_skill():
    query = """
    SELECT skills
    FROM jobs
    WHERE experience_required <= 1
    """

    df = pd.read_sql_query(query, get_connection())

    skills = (
        df["skills"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
        .str.lower()
    )

    skills = skills[skills != '']

    return skills.value_counts().idxmax() if not skills.empty else 'N/A'


def top_skills_chart():
    query = """
    SELECT skills
    FROM jobs
    WHERE experience_required <= 1
    """

    df = pd.read_sql_query(query, get_connection())

    skills = (
        df["skills"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
        .str.lower()
    )

    skills = skills[skills != '']

    return skills.value_counts().head(10).to_dict()