let token = "";

$("#login").click(() => {
    $.ajax({
        url: "/auth/login",
        type: "POST",
        contentType: "application/json",
        data: JSON.stringify({
            username: $("#user").val(),
            password: $("#pass").val()
        }),
        success: (res) => {
            token = res.access_token;
            alert("Login correcto");
        },
        error: () => alert("Error de login")
    });
});

$("#load").click(() => {
    $.ajax({
        url: "/items/",
        type: "GET",
        headers: {
            Authorization: "Bearer " + token
        },
        success: (res) => {
            $("#list").empty();
            res.data.forEach(i => {
                $("#list").append(`<li>${i}</li>`);
            });
        },
        error: () => alert("Acceso no autorizado")
    });
});
