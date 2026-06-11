fetch("http://13.53.88.22:5000/dashboard-data")
    .then(response => {
        if (!response.ok) {
            throw new Error("Network response failed");
        }
        return response.json();
    })
    .then(data => {
        console.log(data);

        document.getElementById("totalJobs").innerText =
            data.kpis.total_jobs;
        document.getElementById("average-entry-salary").innerText =
            `$${data.kpis.avg_salary.toFixed(0)}`;
        document.getElementById("highest-paying-role").innerText =
            data.top_role.job_title
                .replace(/\s*\(f\/m\/d\)/gi, '')
                .toUpperCase();
        document.getElementById("top_skill").innerText =
            data.top_skill || 'N/A';
    })
    .catch(error => {
        console.error("Fetch error:", error);
    });


const form = document.getElementById("filterForm");

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const location = document.getElementById("location").value;
    const jobType = document.getElementById("job_type").value;

    try {
        const res = await fetch(
            `http://13.53.88.22:5000/dashboard-data?location=${location}&job_type=${jobType}`
        );

        const data = await res.json();

        renderTable(data.jobs);

    } catch (error) {
        console.error("Error fetching data:", error);
    }
});


function renderTable(jobs) {

    const tbody = document.getElementById("jobsTableBody");

    tbody.innerHTML = "";

    jobs.forEach(job => {

        const cleanTitle = job.job_title
            .replace(/\s*\((f|m|w)\/(f|m|d|w)\/?(d)?\)/gi, '')
            .toUpperCase();

        tbody.innerHTML += `
            <tr>
                <td>${cleanTitle}</td>
                <td>$${Number(job.avg_salary).toFixed(2)}</td>
                <td>${job.demand}</td>
            </tr>
        `;
    });
}

function renderTable1(jobs) {

    const tbody = document.getElementById("high-demand_jobs_body");

    tbody.innerHTML = "";

    jobs.forEach(job => {

        const cleanTitle = job.job_title
            .replace(/\s*\((f|m|w)\/(f|m|d|w)\/?(d)?\)/gi, '')
            .toUpperCase();

        tbody.innerHTML += `
            <tr>
                <td>${cleanTitle}</td>
                <td>$${Number(job.avg_salary).toFixed(2)}</td>
                <td>${job.demand}</td>
            </tr>
        `;
    });
}


window.addEventListener("DOMContentLoaded", async () => {

    const res = await fetch("http://13.53.88.22:5000/dashboard-data");
    const data = await res.json();

    const labels = data.chart_labels;
    const values = data.chart_values;

    const skillsLabels = data.skills_label;
    const skillsValues = data.skills_values;

    const demandLabels = data.demand_labels;
    const demandValues = data.demand_values;

    const ctx = document.getElementById('salaryChart');

    new Chart(ctx, {
        type: 'bar',

        data: {
            labels: labels,

            datasets: [{
                label: 'Average Salary',
                data: values
            }]
        },

        options: {
            responsive: true,
            scales: {
                x: {
                    ticks: {
                        maxRotation: 45,
                        minRotation: 45
                    }
                },
                y: {
                    beginAtZero: true
                }
            }
        }
    });


    const skillsCtx = document.getElementById('skillsChart');

    new Chart(skillsCtx, {

        type: 'bar',

        data: {
            labels: skillsLabels,

            datasets: [{
                label: 'Skill Demand',
                data: skillsValues
            }]
        },

        options: {
            responsive: true,
            scales: {
                x: {
                    ticks: {
                        maxRotation: 45,
                        minRotation: 45
                    }
                },
                y: {
                    beginAtZero: true
                }
            }
        }

    });


    const demandCtx = document.getElementById('demandChart');

    new Chart(demandCtx, {

        type: 'bar',

        data: {
            labels: demandLabels,

            datasets: [{
                label: 'Job Demand',
                data: demandValues
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }

    });




    renderTable(data.jobs);
    renderTable1(data.demand_jobs);
});



