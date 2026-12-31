
const detectorForm = document.getElementById("detectorForm");

if (detectorForm) {
    detectorForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const newsData = {
            headline: document.getElementById("headline").value,
            content: document.getElementById("newsContent").value
        };

        try {
            const response = await fetch(
                "https://truthguard-backend-v56p.onrender.com/news/analyse",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(newsData)
                }
            );

            const result = await response.json();

            if (!response.ok) {
                alert("Analysis failed: " + JSON.stringify(result.detail));
                return;
            }

            document.getElementById("resultMessage").innerHTML =
                "<strong>Prediction:</strong> " + result.prediction +
                "<br><strong>Confidence:</strong> " + result.confidence + "%" +
                "<br><strong>Explanation:</strong> " + result.explanation;

            document.getElementById("result").style.display = "block";

        } catch (error) {
            alert("Unable to connect to the server. Please try again.");
            console.error(error);
        }
    });
}
