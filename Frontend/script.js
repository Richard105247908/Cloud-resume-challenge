async function updateCounter() {
    try {
        const response = await fetch("https://jcibnyas5H.execute-api.eu-west-2.amazonaws.com/count");
        const data = await response.json();
        document.getElementById("counter").innerText = data.views;
    } catch (error) {
        console.error("Error fetching visitor count:", error);
        document.getElementById("counter").innerText = "Error";
    }
}

updateCounter();
