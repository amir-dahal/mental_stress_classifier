document.addEventListener("DOMContentLoaded", () => {
    const sliders = document.querySelectorAll('input[type="range"]');
    const progressBar = document.getElementById("progressBar");

    if (!progressBar) return;

    sliders.forEach(slider => {
        slider.addEventListener("input", () => {
            const filled = [...sliders].filter(s => s.value > 1).length;
            const percent = (filled / sliders.length) * 100;
            progressBar.style.width = percent + "%";
        });
    });
});