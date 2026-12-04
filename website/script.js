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