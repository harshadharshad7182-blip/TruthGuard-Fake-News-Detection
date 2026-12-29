
const loginForm = document.getElementById("loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const email = document.getElementById("loginEmail").value;
        const password = document.getElementById("loginPassword").value;

        const loginData = {
            email: email,
            password: password
        };

        try {
            const response = await fetch("http://127.0.0.1:8000/users/login", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(loginData)
            });

            const result = await response.json();

            if (!response.ok) {
                alert("Login failed: " + JSON.stringify(result.detail));
                return;
            }

            alert("Login successful! Welcome, " + result.name);

            loginForm.reset();

        } catch (error) {
            alert("Unable to connect to the server. Please try again.");
            console.error(error);
        }
    });
}
