
const API_URL = "http://127.0.0.1:8000/dashboard";

async function loadDashboard() {
    try {
        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("Failed to load dashboard");
        }

        const data = await response.json();

        document.getElementById("totalTests").innerText =
            data.total_tests ?? 0;

        document.getElementById("totalMutants").innerText =
            data.total_mutants ?? 0;

        document.getElementById("killedMutants").innerText =
            data.killed_mutants ?? 0;

        const score = Number(data.mutation_score) || 0;

        document.getElementById("mutationScore").innerText =
            score + "%";

        document.getElementById("progressBar").style.width =
            Math.min(100, Math.max(0, score)) + "%";

        document.getElementById("summary").innerText =
            "Your mutation testing score is " + score + "%.";

    } catch (error) {
        document.getElementById("summary").innerText =
            "Unable to connect to FastAPI. Please start the backend.";
        console.error(error);
    }
}

async function runTesting() {
    alert("Mutation testing API is not connected yet.");
}

loadDashboard();
