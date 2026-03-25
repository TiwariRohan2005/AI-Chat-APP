let user_id = "user_" + Math.random();

async function send() {
    let input = document.getElementById("input");
    let chat = document.getElementById("chat");

    let message = input.value;

    chat.innerHTML += `<div class="msg user">${message}</div>`;

    let res = await fetch("http://127.0.0.1:5000/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            user_id: user_id,
            message: message
        })
    });

    let data = await res.json();

    chat.innerHTML += `<div class="msg bot">${data.reply}</div>`;

    input.value = "";
}