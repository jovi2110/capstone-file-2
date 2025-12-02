// Function to fetch summary from Flask backend
async function fetchSummary() {
    let urlInput = document.getElementById("videoUrl").value;

    if (!urlInput) {
        alert("Please enter a YouTube URL.");
        return;
    }

    try {
        let response = await fetch("http://127.0.0.1:5000/summarize", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ url: urlInput })
        });

        let result = await response.json();
        document.getElementById("summaryOutput").innerText = result.summary || result.error;
    } catch (error) {
        console.error("Error fetching summary:", error);
        document.getElementById("summaryOutput").innerText = "An error occurred. Please try again.";
    }
}

// Attach function to button click
documen
