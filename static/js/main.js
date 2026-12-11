
document.addEventListener("DOMContentLoaded", function () {

    // Confirmación antes de eliminar elementos
    const deleteLinks = document.querySelectorAll(".delete-link");

    deleteLinks.forEach(function (link) {
        link.addEventListener("click", function (event) {
            const confirmed = confirm(
                "¿Estás segura de que querés eliminar este elemento? Esta acción no se puede deshacer."
            );

            if (!confirmed) {
                event.preventDefault();
            }
        });
    });

});
