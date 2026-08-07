const form = document.getElementById("uploadForm");
const result = document.getElementById("result");

form.addEventListener("submit", async (e) => {

    e.preventDefault();

    const input = document.getElementById("file");

    if (input.files.length === 0) {

        alert("Выберите файл");

        return;

    }

    const data = new FormData();

    data.append("file", input.files[0]);

    result.textContent = "Загрузка...";

    try {

        const response = await fetch("/api/upload", {

            method: "POST",

            body: data

        });

        const json = await response.json();

        result.textContent =
            JSON.stringify(json, null, 4);

    }

    catch (err) {

        result.textContent =
            err.toString();

    }

});
