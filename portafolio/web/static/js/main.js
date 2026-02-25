document.addEventListener("DOMContentLoaded", function () {

    if (modal === "contacto_ok") {
        const modalContacto = new bootstrap.Modal(
            document.getElementById("contactoOkModal")
        );
        modalContacto.show();
    }

});