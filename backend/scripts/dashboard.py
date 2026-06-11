import matplotlib.pyplot as plt
import textwrap
from backend.scripts.queries import top_paying_roles, demand_vs_salary, top_skills

def run_dashboard():

    roles_df = top_paying_roles()
    demand_df = demand_vs_salary()
    skills_df = top_skills()

    # ========================
    # 1. Top Paying Roles
    # ========================
    plt.figure(figsize=(12, 8))

    # Wrap long job titles for better display
    wrapped_titles = [textwrap.fill(title, width=18) for title in roles_df["job_title"]]
    plt.barh(wrapped_titles, roles_df["avg_salary"])
    plt.title("Top Paying Entry-Level Roles")
    plt.gca().invert_yaxis()

    # ========================
    # 2. Demand vs Salary
    # ========================
    plt.figure(figsize=(10, 5))
    plt.scatter(demand_df["demand"], demand_df["avg_salary"])
    plt.title("Demand vs Salary")
    plt.xlabel("Demand")
    plt.ylabel("Average Salary")

    # ========================
    # 3. Top Skills
    # ========================
    plt.figure(figsize=(10, 5))
    plt.barh(skills_df.index, skills_df.values)
    plt.title("Top Skills (Entry-Level)")
    plt.gca().invert_yaxis()

    plt.show()