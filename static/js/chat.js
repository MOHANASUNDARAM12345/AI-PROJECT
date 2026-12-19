// CampusSphere AI — suggested-question chips fill the chat box.
// Progressive enhancement only: the form works without JavaScript.
(function () {
    var input = document.getElementById("question");
    var chips = document.querySelectorAll(".chip[data-question]");
    chips.forEach(function (chip) {
        chip.addEventListener("click", function () {
            if (input) {
                input.value = chip.getAttribute("data-question");
                input.focus();
                if (input.form) { input.form.submit(); }
            }
        });
    });
})();
