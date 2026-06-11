import pandas as pd
import sqlite3

def load_jobs_data():
    
    jobs_df = pd.read_csv('data/job_market.csv')

    jobs_df.columns = jobs_df.columns.str.lower().str.strip()

    jobs_df = jobs_df.dropna(subset=["salary_min", "salary_max"])

    jobs_df['experience_required'] = jobs_df['experience_required'].fillna(0)

    jobs_df["experience_required"] = pd.to_numeric(
        jobs_df["experience_required"],
        errors='coerce'
    ).fillna(0)

    jobs_df["skills"] = jobs_df["skills"].fillna("")

    jobs_df["job_title"] = jobs_df["job_title"].str.lower().str.strip()

    jobs_df["location"] = jobs_df["location"].str.lower().str.strip()

    jobs_df["avg_salary"] = (
        jobs_df["salary_min"] + jobs_df["salary_max"]
    ) / 2

    conn = sqlite3.connect('db/jobs.db')

    jobs_df.to_sql(
        'jobs',
        con=conn,
        if_exists='replace',
        index=False
    )

    conn.close()

    print("Database loaded successfully.")