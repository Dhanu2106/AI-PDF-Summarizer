
const fileInput = document.getElementById("pdfFile");

fileInput.addEventListener("change", function () {
    const file = this.files[0];

    document.getElementById("fileName").innerText =
        file ? file.name : "No file selected";
});


async function uploadPDF() {

    const file = fileInput.files[0];

    const output = document.getElementById("output");
    const summary = document.getElementById("summary");
    const loading = document.getElementById("loading");
    const status = document.getElementById("status");
    const uploadBtn = document.getElementById("uploadBtn");
    const downloadBtn = document.getElementById("downloadBtn");

    if (!file) {
        alert("Please select a PDF file!");
        return;
    }

    if (!file.name.toLowerCase().endsWith(".pdf")) {
        alert("Only PDF files are allowed!");
        return;
    }

    const formData = new FormData();
    formData.append("pdf", file);

    output.innerText = "Extracting PDF text...";
    summary.innerText = "Generating summary...";
    status.innerText = "";
    loading.classList.remove("hidden");

    uploadBtn.disabled = true;
    downloadBtn.disabled = true;

    try {

        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to process PDF.");
        }

        output.innerText = result.text;
        summary.innerText = result.summary;

        status.innerText = "PDF summarized successfully!";
        downloadBtn.disabled = false;

    } catch (error) {

        output.innerText = "Unable to extract PDF text.";
        summary.innerText = "Summary generation failed.";
        status.innerText = error.message;

    } finally {

        loading.classList.add("hidden");
        uploadBtn.disabled = false;

    }
}


function downloadSummary() {

    const summary = document.getElementById("summary").innerText;

    if (
        !summary ||
        summary === "Your summary will appear here." ||
        summary === "Generating summary..."
    ) {
        alert("Please generate a summary first!");
        return;
    }

    const blob = new Blob([summary], {
        type: "text/plain;charset=utf-8"
    });

    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");
    link.href = url;
    link.download = "PDF_Summary.txt";

    link.click();

    URL.revokeObjectURL(url);
}
