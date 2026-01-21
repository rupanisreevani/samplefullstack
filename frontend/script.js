document.getElementById("feedbackForm").addEventListener("submit", function (e) {
    e.preventDefault(); // ✅ stops page reload

    fetch("http://127.0.0.1:8000/api/feedback/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            name: document.getElementById("name").value,
            email: document.getElementById("email").value,
            message: document.getElementById("message").value
        })
    })
    .then(response => response.json())
    .then(data => {
        alert(data.message);

        // clear form
        document.getElementById("feedbackForm").reset();
    })
    .catch(error => console.error("Error:", error));
});
