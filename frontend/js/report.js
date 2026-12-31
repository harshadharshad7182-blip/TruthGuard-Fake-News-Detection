
const reportForm = document.getElementById("reportForm");

if (reportForm) {
    reportForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const reportData = {
            reporter_name: document.getElementById("reporterName").value,
            news_headline: document.getElementById("newsHeadline").value,
            news_url: document.getElementById("newsUrl").value || null,
            news_platform: document.getElementById("newsPlatform").value,
            report_reason: document.getElementById("reportReason").value
        };

        try {
            const response = await fetch(
                "https://truthguard-backend-v56p.onrender.com/reports/",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(reportData)
                }
            );

            const result = await response.json();

            if (!response.ok) {
                alert("Error: " + JSON.stringify(result.detail));
                return;
            }

            alert(
                "Report submitted successfully!\n" +
                "Report ID: " + result.id + "\n" +
                "Status: " + result.status
            );

            reportForm.reset();

        } catch (error) {
            alert("Unable to connect to the server. Please try again.");
            console.error(error);
        }
    });
}
