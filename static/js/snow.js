for (let i = 0; i < 40; i++) {
    let snow = document.createElement('div');

    snow.className = 'snowflake';
    snow.innerHTML = '❄';

    snow.style.left = Math.random() * 100 + 'vw';
    snow.style.fontSize = Math.random() * 14 + 10 + 'px';
    snow.style.animationDuration = Math.random() * 8 + 6 + 's';
    snow.style.animationDelay = Math.random() * -10 + 's';

    document.body.appendChild(snow);
}
