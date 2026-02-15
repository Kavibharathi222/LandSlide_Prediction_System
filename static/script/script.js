document.addEventListener("DOMContentLoaded", function () {
    document.getElementById("startMonitoring").addEventListener("click", function () {
        let selectedRainfall = document.querySelector('input[name="rainfall"]:checked');

        if (!selectedRainfall) {
            alert("Please select a rainfall value before starting monitoring.");
            return;
        }

        fetch("/start-monitoring", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ rainfall: selectedRainfall.value })
        })
        .then(response => response.json())
        .then(data => {
            alert(data.message);  
            window.location.href = "/monitoring"; 
        })
        .catch(error => console.error("Error:", error));
    });
});

document.addEventListener("DOMContentLoaded", function () {
    document.getElementById("stopButton").addEventListener("click", function () {
        fetch("/stop-monitoring", { method: "POST" })
            .then(response => response.json())
            .then(data => {
                alert(data.message); // Show success message
                window.location.href = "/"; // Redirect to home page after stopping
            })
            .catch(error => console.error("Error:", error));
    });
});


// document.getElementById('startMonitoring').addEventListener('click', function () {
//     window.location.href = "/monitoring";  // Redirect to the monitoring page
// });