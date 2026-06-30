const slides = document.querySelectorAll(".hero-slide");

let current = 0;

setInterval(() => {

    slides[current].classList.remove("active");

    current++;

    if(current >= slides.length){
        current = 0;
    }

    slides[current].classList.add("active");

}, 3000);

document.addEventListener("DOMContentLoaded", function () {

    const chatbotBtn = document.getElementById("chatbot-btn");
    const chatbox = document.getElementById("chatbox");

    if (chatbotBtn && chatbox) {
        chatbotBtn.addEventListener("click", function () {

            if (chatbox.style.display === "block") {
                chatbox.style.display = "none";
            } else {
                chatbox.style.display = "block";
            }

        });
    }

});

function sendMessage() {

    let input = document.getElementById("user-input");
    let message = input.value.toLowerCase();

    let reply = "Sorry, I didn't understand.";

    if (message.includes("delivery")) {
        reply = "We deliver fresh dry fruits across India.";
    }
    else if (message.includes("payment")) {
        reply = "We accept UPI, cards and cash on delivery.";
    }
    else if (message.includes("almonds")) {
        reply = "Premium Almonds are available at ₹500 per kg.";
    }
    else if (message.includes("contact")) {
        reply = "You can contact us through WhatsApp or our Contact page.";
    }

    document.getElementById("chat-body").innerHTML +=
        "<p><b>You:</b> " + message + "</p>" +
        "<p><b>Bot:</b> " + reply + "</p>";

    input.value = "";
}

