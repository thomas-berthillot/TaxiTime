const API_URL = "https://taxitime-api.onrender.com";

const hourSelect = document.getElementById("hour");
const airlineSelect = document.getElementById("airline");
const destinationSelect = document.getElementById("destination");
const status = document.getElementById("status");

function fillSelect(selectElement, values, placeholder) {
    selectElement.replaceChildren(new Option(placeholder, ""));

    for (const value of values) {
        selectElement.add(new Option(value, value));
    }
}

async function loadOptions() {
    status.textContent = "Loading options...";

    try {
        const response = await fetch(`${API_URL}/options`);

        if (!response.ok) {
            throw new Error(`API error: ${response.status}`);
        }

        const options = await response.json();

        fillSelect(hourSelect, options.hours, "-- Hour --");
        fillSelect(airlineSelect, options.airlines, "-- Airline --");
        fillSelect(destinationSelect, options.destinations, "-- Destination --");

        status.textContent = "Options loaded.";

    } catch (error) {
        status.textContent = "Unable to load flight options.";
        console.error(error);
    }
}

loadOptions();

const flightDateInput = document.getElementById("flight-date");
const predictionForm = document.getElementById("prediction-form");
const predictButton = document.getElementById("predict-button");
const resultSection = document.getElementById("result");
const predictionValue = document.getElementById("prediction-value");

async function predictFlight() {

    const payload = {
        flight_date: flightDateInput.value,
        hour: Number(hourSelect.value),
        airline: airlineSelect.value,
        destination: destinationSelect.value
    };

    resultSection.hidden = true;
    status.textContent = "Predicting...";
    predictButton.disabled = true;

    try {
        const response = await fetch(`${API_URL}/predict`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || `HTTP error: ${response.status}`);
        }

        const minutes = Number(data.taxiout_minutes);

        predictionValue.textContent = `${minutes.toFixed(2)} minutes`;
        resultSection.hidden = false;
        status.textContent = "Prediction completed.";

    } catch (error) {
        console.error("Prediction error:", error);
        status.textContent = `Prediction failed: ${error.message}`;

    } finally {
        predictButton.disabled = false;
    }
}

if (!response.ok) {
    throw new Error(data.detail || `HTTP error: ${response.status}`);
}


predictionForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    await predictFlight();
});