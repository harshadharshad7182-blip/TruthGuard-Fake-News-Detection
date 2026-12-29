
const quizForm = document.getElementById("quizForm");

if (quizForm) {
    quizForm.addEventListener("submit", function (event) {
        event.preventDefault();

        const answers = {
            q1: "b",
            q2: "c",
            q3: "a",
            q4: "b",
            q5: "c"
        };

        let score = 0;

        for (const question in answers) {
            const selected = document.querySelector(
                `input[name="${question}"]:checked`
            );

            if (selected && selected.value === answers[question]) {
                score++;
            }
        }

        document.getElementById("score").textContent =
            `You scored ${score} out of 5.`;

        document.getElementById("quizResult").style.display = "block";
    });
}
