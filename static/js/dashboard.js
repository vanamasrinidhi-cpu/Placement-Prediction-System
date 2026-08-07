// static/js/dashboard.js
document.addEventListener('DOMContentLoaded', function() {

    // Fetch Metrics
    fetch('/api/metrics')
        .then(res => res.json())
        .then(data => {
            document.getElementById('total_students').innerText = data.total_students.toLocaleString();
            document.getElementById('placed_students').innerText = data.placed_students.toLocaleString();
            document.getElementById('avg_cgpa').innerText = data.avg_cgpa;
            document.getElementById('avg_salary').innerText = data.avg_salary;
        });

    // Fetch Placement Status Pie Chart
    fetch('/api/placement_status')
        .then(res => res.json())
        .then(data => {
            const ctx = document.getElementById('placementPieChart').getContext('2d');
            new Chart(ctx, {
                type: 'doughnut',
                data: {
                    labels: data.labels,
                    datasets: [{
                        data: data.data,
                        backgroundColor: ['#2ecc71', '#e74c3c', '#f1c40f']
                    }]
                }
            });
        });

    // Fetch CGPA Distribution Bar Chart
    fetch('/api/cgpa_distribution')
        .then(res => res.json())
        .then(data => {
            const ctx = document.getElementById('cgpaBarChart').getContext('2d');
            new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: data.labels,
                    datasets: [{
                        label: 'Number of Students',
                        data: data.data,
                        backgroundColor: '#3498db'
                    }]
                },
                options: {
                    scales: { y: { beginAtZero: true } }
                }
            });
        });
});