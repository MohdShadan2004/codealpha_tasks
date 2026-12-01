
const translateBtn = document.getElementById("translateBtn");
const copyBtn = document.getElementById("copyBtn");

const inputText = document.getElementById("inputText");
const outputText = document.getElementById("outputText");

const sourceLanguage = document.getElementById("sourceLanguage");
const targetLanguage = document.getElementById("targetLanguage");

translateBtn.addEventListener("click", async function () {

    const text = inputText.value.trim();
    const source = sourceLanguage.value;
    const target = targetLanguage.value;

    if (!text) {
        alert("Please enter some text!");
        return;
    }

    if (new TextEncoder().encode(text).length > 450) {
        alert("Please enter shorter text (maximum 450 bytes).");
        return;
    }

    if (target === source && source !== "auto") {
        alert("Please select different languages!");
        return;
    }

    translateBtn.disabled = true;
    translateBtn.textContent = "Translating...";
    outputText.value = "Please wait...";

    try {

        const response = await fetch("/translate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                text: text,
                source: source,
                target: target
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Translation failed");
        }

        outputText.value = data.translated_text;
saveTranslationHistory({
    original: text,
    translated: data.translated_text,
    source: source,
    target: target
});
        if (source === "auto") {
            alert("Detected language: " + data.detected_language);
        }

    } catch (error) {

        outputText.value = "";
        alert(error.message);

        console.error(error);

    } finally {

        translateBtn.disabled = false;
        translateBtn.textContent = "Translate Text";

    }

});

copyBtn.addEventListener("click", async function () {

    const translatedText = outputText.value.trim();

    if (!translatedText || translatedText === "Please wait...") {
        alert("No translated text available!");
        return;
    }

    try {

        await navigator.clipboard.writeText(translatedText);
        alert("Translation copied successfully!");

    } catch (error) {

        alert("Unable to copy translation.");

    }

});

const swapBtn = document.getElementById("swapBtn");

swapBtn.addEventListener("click", function () {

    const source = sourceLanguage.value;
    const target = targetLanguage.value;

    if (source === "auto") {
        alert("Please select a source language first.");
        return;
    }

    sourceLanguage.value = target;
    targetLanguage.value = source;

    const oldInput = inputText.value;
    inputText.value = outputText.value;
    outputText.value = oldInput;

});

const speakBtn = document.getElementById("speakBtn");

speakBtn.addEventListener("click", function () {

    const text = outputText.value.trim();

    if (!text || text === "Please wait...") {
        alert("Please translate some text first!");
        return;
    }

    if (!("speechSynthesis" in window)) {
        alert("Text-to-Speech is not supported in this browser.");
        return;
    }

    const speech = new SpeechSynthesisUtterance(text);

    const language = targetLanguage.value;

    const languageCodes = {
        en: "en-US",
        hi: "hi-IN",
        fr: "fr-FR",
        es: "es-ES",
        de: "de-DE"
    };

    speech.lang = languageCodes[language] || "en-US";
    speech.rate = 0.9;

    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(speech);

});

const pauseBtn = document.getElementById("pauseBtn");
const resumeBtn = document.getElementById("resumeBtn");
const stopBtn = document.getElementById("stopBtn");

// Pause Voice
pauseBtn.addEventListener("click", function () {
    window.speechSynthesis.pause();
});

// Resume Voice
resumeBtn.addEventListener("click", function () {
    window.speechSynthesis.resume();
});

// Stop Voice
stopBtn.addEventListener("click", function () {
    window.speechSynthesis.cancel();
});

// Save Translation History
function saveTranslationHistory(item) {

    let history = JSON.parse(
        localStorage.getItem("translationHistory") || "[]"
    );

    history.unshift(item);

    // Keep only latest 10 translations
    history = history.slice(0, 10);

    localStorage.setItem(
        "translationHistory",
        JSON.stringify(history)
    );

    displayTranslationHistory();
}


// Display Translation History
function displayTranslationHistory() {

    const historyList = document.getElementById("historyList");

    const history = JSON.parse(
        localStorage.getItem("translationHistory") || "[]"
    );

    historyList.innerHTML = "";

    if (history.length === 0) {
        historyList.innerHTML = "<li>No translation history yet.</li>";
        return;
    }

    history.forEach(function (item) {

        const li = document.createElement("li");

        li.textContent =
            item.original + " → " + item.translated;

        historyList.appendChild(li);

    });

}

// Load saved history when page opens
displayTranslationHistory();

const clearHistoryBtn = document.getElementById("clearHistoryBtn");

clearHistoryBtn.addEventListener("click", function () {

    const confirmClear = confirm(
        "Are you sure you want to clear all translation history?"
    );

    if (confirmClear) {

        localStorage.removeItem("translationHistory");

        displayTranslationHistory();

        alert("Translation history cleared successfully!");

    }

});
