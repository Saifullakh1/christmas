const snow_canvas = document.getElementById("snow_canvas");
const ctx = snow_canvas.getContext("2d");

snow_canvas.width = window.innerWidth;
snow_canvas.height = window.innerHeight;

const snowflakes = [];

for (let i = 0; i < 100; i++) {
    snowflakes.push({
        x: Math.random() * snow_canvas.width,
        y: Math.random() * snow_canvas.height,
        radius: Math.random() * 3 + 1,
        speed: Math.random() * 2 + 0.5
    });
}

function snowfall() {
    ctx.clearRect(0, 0, snow_canvas.width, snow_canvas.height);
    ctx.fillStyle = "white";

    for (const snow of snowflakes) {
        ctx.beginPath();
        ctx.arc(snow.x, snow.y, snow.radius, 0, Math.PI * 2);
        ctx.fill();

        snow.y += snow.speed;
        snow.x += Math.sin(snow.y / 50) * 0.5;

        if (snow.y > snow_canvas.height) {
            snow.y = -5;
            snow.x = Math.random() * snow_canvas.width;
        }
    }

    requestAnimationFrame(snowfall);
}

window.addEventListener("resize", function () {
    snow_canvas.width = window.innerWidth;
    snow_canvas.height = window.innerHeight;
});

snowfall();