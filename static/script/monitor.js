// Event listener for the 'Back' button
document.getElementById("backButton").addEventListener("click", function() {
    window.location.href = "index.html"; // Redirects to the "index.html" page
});

// Event listener for the 'Stop' button
document.getElementById("stopButton").addEventListener("click", function() {
    window.location.href = "monitoring.html"; // Can be changed to stop or refresh action
});

function fetchPrediction() {
    fetch("/get_prediction")
        .then(response => response.json())
        .then(data => {
            const predictionDiv = document.getElementById("prediction");
            if (data.landslide_status === "Yes") {
                predictionDiv.innerHTML = `
                    <div class="alert alert-danger">
                        🚨 <strong>Landslide Detected!</strong><br>
                        Reason: ${data.reason}
                    </div>
                `;
                predictionDiv.style.display = "block";
            } else {
                predictionDiv.style.display = "none";
            }
        })
        .catch(error => console.error("Error fetching prediction:", error));
}

// Fetch prediction every 5 seconds
setInterval(fetchPrediction, 5000);


// document.addEventListener("DOMContentLoaded", function () {
//     document.getElementById("databaseButton").addEventListener("click", function () {
//         window.location.href = "index.html";  // Redirects back to index.html
//     });
// });

