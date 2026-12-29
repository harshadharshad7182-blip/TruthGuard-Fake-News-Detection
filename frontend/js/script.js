
// Check News Button
const buttons = document.querySelectorAll(".hero button");

buttons[0].addEventListener("click", function () {
    window.location.href = "./news-detector.html";
});

// Learn More Button
buttons[1].addEventListener("click", function () {
    document.querySelector(".features").scrollIntoView({
        behavior: "smooth"
    });
});
