
const registerForm = document.getElementById("registerForm");

if (registerForm) {
    registerForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const name = document.getElementById("registerName").value;
        const email = document.getElementById("registerEmail").value;
        const password = document.getElementById("registerPassword").value;
        const confirmPassword = document.getElementById("confirmPassword").value;

        if (password !== confirmPassword) {
            alert("Passwords do not match!");
            return;
        }

        const userData = {
            name: name,
            email: email,
            password: password
        };

        try {
            const response = await fetch(
                "https://truthguard-backend-v56p.onrender.com/users/register",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(userData)
                }
            );

            const result = await response.json();

            if (!response.ok) {
                alert("Registration failed: " + JSON.stringify(result.detail));
                return;
            }

            alert("Registration successful! You can now log in.");

            registerForm.reset();

            window.location.href = "./login.html";

        } catch (error) {
            alert("Unable to connect to the server. Please try again.");
            console.error(error);
        }
    });
}
