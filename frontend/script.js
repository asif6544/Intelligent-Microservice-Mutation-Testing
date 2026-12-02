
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

        document.getElementById("mutationScore").innerText =
            (data.mutation_score ?? 0) + "%";

        document.getElementById("progressBar").style.width =
            Math.min(100, Math.max(0, Number(data.mutation_score) || 0)) + "%";

        document.getElementById("summary").innerText =
            "Your mutation testing score is " +
            (data.mutation_score ?? 0) + "%.";

        // Show survived and invalid mutants
        const survived = document.getElementById("survivedMutants");
        const invalid = document.getElementById("invalidMutants");

        if (survived) {
            survived.innerText = data.survived_mutants ?? 0;
        }

        if (invalid) {
            invalid.innerText = data.invalid_mutants ?? 0;
        }

    } catch (error) {
        document.getElementById("summary").innerText =
            "Unable to connect to FastAPI. Please start the backend.";

        console.error(error);
    }
}

function runTesting() {
    alert("Mutation testing API is not connected yet.");
}

loadDashboard();
