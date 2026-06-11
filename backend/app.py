import sys
from pathlib import Path
import os
from datetime import datetime
from flask_cors import CORS

print("APP START 1")
# Add parent directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent))
from flask import Flask, jsonify, request
print("APP START 2")
from scripts.queries import top_paying_roles, high_demand_roles, dashboard_kpis, highest_paying_role, most_demanded_skill, top_skills_chart

print("APP START 3")
app = Flask(__name__)
CORS(app)
print("APP START 4")
@app.route("/dashboard-data")
def dashboard_data():
    location = request.args.get("location")
    job_type = request.args.get("job_type")

    # ---- main jobs data (already should be list[dict]) ----
    jobs = top_paying_roles(location=location, job_type=job_type)
    print("APP START 5 - jobs data fetched")

    # ---- chart data ----
    chart_labels = [
        (str(job["job_title"])[:15] + "...") if job["job_title"] and len(str(job["job_title"])) > 15
        else str(job["job_title"])
        for job in jobs
    ]

    chart_values = [job["avg_salary"] for job in jobs]

    # ---- demand data ----
    demand_jobs = high_demand_roles()
    print("APP START 6 - demand jobs data fetched")

    demand_labels = [job["job_title"] for job in demand_jobs]
    demand_values = [job["demand"] for job in demand_jobs]

    # ---- KPIs ----
    kpis = dashboard_kpis()
    print("APP START 7 - KPIs data fetched")

    # ---- top role ----
    top_role = highest_paying_role()
    print("APP START 8 - top role data fetched")

    # ---- skill (string already) ----
    top_skill = most_demanded_skill()
    print("APP START 8.1 - top skill data fetched")

    # ---- skills chart ----
    skills_data = top_skills_chart()
    print("APP START 9 - skills data fetched")

    skills_labels = list(skills_data.keys())
    skills_values = list(skills_data.values())

    # ---- response ----
    response = {
        "jobs": jobs,
        "demand_jobs": demand_jobs,
        "selected_location": location,
        "selected_job_type": job_type,
        "chart_labels": chart_labels,
        "chart_values": chart_values,
        "kpis": kpis,
        "top_role": top_role,
        "top_skill": top_skill,
        "skills_label": skills_labels,
        "skills_values": skills_values,
        "demand_labels": demand_labels,
        "demand_values": demand_values
    }

    print("APP START 10 - response prepared")
    return jsonify(response)

@app.route("/top-roles")
def get_top_roles():
    
    location = request.args.get("location")
    job_type = request.args.get("job_type")

    df = top_paying_roles(location=location, job_type=job_type)

    return jsonify(df)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)