
const button = document.getElementById("classifyButton");
const input = document.getElementById("itemInput");

const result = document.getElementById("result");
const errorMessage = document.getElementById("errorMessage");

button.addEventListener("click", classifyItem);

input.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        classifyItem();
    }
});

async function classifyItem() {

    const item = input.value.trim();

    result.classList.add("hidden");
    errorMessage.textContent = "";

    if (!item) {
        errorMessage.textContent = "Please enter an item first!";
        return;
    }

    button.disabled = true;
    button.textContent = "Identifying...";

    try {

        const response = await fetch("/api/classify", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                item: item
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        document.getElementById("resultIcon").textContent =
            data.icon;

        document.getElementById("resultCategory").textContent =
            data.category;

        document.getElementById("resultItem").textContent =
            "Item: " + data.item;

        document.getElementById("resultDisposal").textContent =
            data.disposal;

        result.style.background = data.color || "#F1F7F1";

        result.classList.remove("hidden");

    } catch (error) {

        errorMessage.textContent = error.message;

    } finally {

        button.disabled = false;
        button.textContent = "Identify";

    }
}
