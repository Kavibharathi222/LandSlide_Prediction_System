document.addEventListener("DOMContentLoaded", function() {
    document.getElementById("storeBtn").addEventListener("click", storeData);
    document.getElementById("fetchBtn").addEventListener("click", fetchData);
});

function storeData() {
    const data = {
        moisture: document.getElementById("moisture").value,
        rainfall: document.getElementById("rainfall").value,
        vibration: document.getElementById("vibration").value,
        risk: document.getElementById("risk").value
    };

    fetch("http://127.0.0.1:5000/store-data", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(response => {
        alert(response.message || response.error);
    })
    .catch(error => console.error("Error:", error));
}

function fetchData() {
    fetch("http://127.0.0.1:5000/get-data")
    .then(response => response.json())
    .then(data => {
        let table = "<tr><th>Moisture</th><th>Rainfall</th><th>Vibration</th><th>Risk</th><th>Timestamp</th></tr>";
        data.forEach(row => {
            table += `<tr>
                <td>${row.moisture}</td>
                <td>${row.rainfall}</td>
                <td>${row.vibration}</td>
                <td>${row.risk}</td>
                <td>${row.timestamp}</td>
            </tr>`;
        });
        document.getElementById("dataTable").innerHTML = table;
    })
    .catch(error => console.error("Error:", error));
}
