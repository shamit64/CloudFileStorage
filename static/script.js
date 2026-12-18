const searchInput = document.getElementById("searchInput");

if (searchInput) {

    searchInput.addEventListener("keyup", function () {

        const searchText = this.value.toLowerCase();

        const rows = document.querySelectorAll(
            "#fileTable tbody tr"
        );

        rows.forEach(function (row) {

            const fileName = row
                .querySelector(".file-info strong")
                .textContent
                .toLowerCase();

            if (fileName.includes(searchText)) {

                row.style.display = "";

            } else {

                row.style.display = "none";

            }

        });

    });

}


// Drag-and-drop upload: drop a file anywhere on the upload card to select it,
// then press "Upload File" (or it shows which file was picked with "Choose File").
const dropZone = document.getElementById("dropZone");
const fileInput = document.getElementById("file-upload");
const selectedFile = document.getElementById("selectedFile");

function showSelectedFile() {

    selectedFile.textContent = fileInput.files.length
        ? "Selected: " + fileInput.files[0].name
        : "";

}

if (dropZone && fileInput && selectedFile) {

    fileInput.addEventListener("change", showSelectedFile);

    ["dragenter", "dragover"].forEach(function (type) {

        dropZone.addEventListener(type, function (event) {

            event.preventDefault();
            dropZone.classList.add("dragging");

        });

    });

    ["dragleave", "drop"].forEach(function (type) {

        dropZone.addEventListener(type, function (event) {

            event.preventDefault();
            dropZone.classList.remove("dragging");

        });

    });

    dropZone.addEventListener("drop", function (event) {

        const files = event.dataTransfer.files;

        if (!files.length) {
            return;
        }

        // The form uploads one file at a time, so keep only the first one
        const transfer = new DataTransfer();
        transfer.items.add(files[0]);
        fileInput.files = transfer.files;

        showSelectedFile();

    });

}
