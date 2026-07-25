async function sendMessage() {

    const input = document.getElementById("message");

    const chat = document.getElementById("chat-box");

    const message = input.value.trim();

    if(message==="") return;

    chat.innerHTML += `
    <div class="user-msg">
        <b>You</b><br>
        ${message}
    </div>
    `;

    input.value="";

    const response = await fetch("/ask",{

        method:"POST",

        headers:{
            "Content-Type":"application/x-www-form-urlencoded"
        },

        body:`message=${encodeURIComponent(message)}`
    });

    const data=await response.json();

    chat.innerHTML += `
    <div class="bot-msg">
        <b>AI Assistant</b><br>
        ${data.reply.replace(/\n/g,"<br>")}
    </div>
    `;

    chat.scrollTop=chat.scrollHeight;

}