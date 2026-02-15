async function fetchWeather() {
    let place = document.getElementById("cityInput").value.trim();
    let weatherInfoDiv = document.getElementById("weather-info");

    if (!place) {
        weatherInfoDiv.innerHTML = "<p>Please enter a city name.</p>";
        return;
    }

    weatherInfoDiv.innerHTML = "<p>Loading...</p>";

    let response = await fetch(`/get_weather?city=${place}`);
    let data = await response.json();

    if (response.ok) {
        weatherInfoDiv.innerHTML = `<br><br><br>
            <h2>${data.city}</h2><br>
            <p>Temperature: ${data.temperature}°C</p><br>
            <p>Humidity: ${data.humidity}%</p><br>
            <p>Wind Speed: ${data.wind_speed} m/s</p><br>
            <img src="${data.icon}" alt="Weather Icon"><br>
            <p>${data.description}</p><br><br>
        `;
    } else {
        weatherInfoDiv.innerHTML = "<p>City not found!</p>";
    }
}

// Redirect to weather forecast page when "Forecast" button is clicked
function redirectToWeatherPage() {
    window.location.href = "/weather";
}
