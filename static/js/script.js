async function predictText() {

    const sentence = document.getElementById("sentence").value;

    if (sentence.trim() === "") {
        alert("Please enter a sentence.");
        return;
    }

    const response = await fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            sentence: sentence
        })
    });

    const data = await response.json();

    const suggestionsDiv = document.getElementById("suggestions");

    if (data.suggestions.length === 0) {
        suggestionsDiv.innerHTML = "<p>No prediction found.</p>";
        return;
    }

    let html = "";

    data.suggestions.forEach(word => {
        html += `<button style="margin:5px;">${word}</button>`;
    });

    suggestionsDiv.innerHTML = html;
}


async function addSentence() {

    const sentence = document.getElementById("sentence").value;

    if (sentence.trim() === "") {
        alert("Please enter a sentence.");
        return;
    }

    const response = await fetch("/add_word", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            sentence: sentence
        })
    });

    const data = await response.json();

    alert(data.message);
}