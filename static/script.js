function updateUI(data) {
    const level = data.level;

    document.getElementById("battery-text").innerText = level + "%";
    document.getElementById("mode").innerText = data.mode;
    document.getElementById("charging").innerText = data.charging ? "Yes 🔌" : "No";
    document.getElementById("health").innerText = data.health;
    document.getElementById("alert").innerText = data.alert;

    const fill = document.getElementById("battery-fill");
    fill.style.width = level + "%";

    if (level > 50) fill.style.background = "limegreen";
    else if (level > 20) fill.style.background = "orange";
    else fill.style.background = "red";
}

function fetchStatus() {
    fetch("/status")
        .then(res => res.json())
        .then(data => updateUI(data));
}

function setMode(mode) {
    fetch("/set_mode", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({mode})
    });
}

function toggleCharge(state) {
    fetch("/charge", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({state})
    });
}

setInterval(fetchStatus, 1500);
fetchStatus();
