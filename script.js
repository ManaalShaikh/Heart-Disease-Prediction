// Wait until page loads
document.addEventListener("DOMContentLoaded", function () {

    // Get the prediction form
    const form = document.querySelector("form");

    if (form) {

        form.addEventListener("submit", function (e) {

            const inputs = document.querySelectorAll("input[required]");

            let valid = true;

            inputs.forEach(function (input) {

                if (input.value.trim() === "") {

                    valid = false;

                    input.style.border = "2px solid red";

                } else {

                    input.style.border = "1px solid #ced4da";

                }

            });

            if (!valid) {

                e.preventDefault();

                alert("Please fill all required fields.");

            }

        });

    }

    // Smooth animation for form card
    const card = document.querySelector(".prediction-card");

    if (card) {

        card.style.opacity = "0";
        card.style.transform = "translateY(40px)";

        setTimeout(function () {

            card.style.transition = "all 0.8s ease";

            card.style.opacity = "1";

            card.style.transform = "translateY(0)";

        }, 200);

    }

});