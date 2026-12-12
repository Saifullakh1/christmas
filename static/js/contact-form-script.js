$("#contactForm").validator().on("submit", function (event) {
    if (event.isDefaultPrevented()) {
        // handle the invalid form...
        formError();
        submitMSG(false, "Did you fill in the form properly?");
    } else {
        // everything looks good!
        event.preventDefault();
        submitForm();
    }
});



function submitForm(){
    var $form = $("#contactForm");
    var $button = $("#submit");

    $button.prop("disabled", true);

    $.ajax({
        type: "POST",
        url: $form.attr("action"),
        data: new FormData($form[0]),
        processData: false,
        contentType: false,
        dataType: "json"
    }).done(function (data) {
        if (data.success) {
            formSuccess();
            addTestimonial(data);
        } else {
            formError();
            submitMSG(false, data.message || "Something went wrong.");
        }
    }).fail(function (xhr) {
        var msg = (xhr.responseJSON && xhr.responseJSON.message)
            || "Something went wrong. Please try again.";

        formError();
        submitMSG(false, msg);
    }).always(function () {
        $button.prop("disabled", false);
    });
}


    // отправляем форму в Django (deals.views.testimonial_add) вместе с фото и csrf-токеном
    $.ajax({
        type: "POST",
        url: $form.attr("action"),
        data: new FormData($form[0]),
        processData: false,
        contentType: false,
        dataType: "json"
    }).done(function (data) {
        formSuccess();
        addTestimonial(data);
    }).fail(function (xhr) {
        var msg = (xhr.responseJSON && xhr.responseJSON.message) || "Something went wrong. Please try again.";
        formError();
        submitMSG(false, msg);
    }).always(function () {
        $button.prop("disabled", false);
    });
}

// добавляет только что отправленный отзыв в слайдер Testimonial и показывает его
function addTestimonial(data){
    var $slider = $("#client_slider");

    // на страницах без слайдера (например, страница сделки) переходим на главную к отзывам
    if (!$slider.length) {
        setTimeout(function () {
            window.location.href = $("#contactForm").data("home") + "#testi";
        }, 1500);
        return;
    }

    var $inner = $slider.find(".carousel-inner");
    var $indicators = $slider.find(".carousel-indicators");
    var index = $inner.children(".carousel-item").length;

    var $img = $('<div class="testimonial_img"></div>');
    if (data.image) {
        $img.append($('<img width="150" height="150" class="d-block rounded-circle">').attr({src: data.image, alt: data.title}));
    } else {
        $img.append($('<div class="testi-avatar"></div>').text(data.title.charAt(0).toUpperCase()));
    }

    var $item = $('<div class="carousel-item text-center"></div>')
        .append($img)
        .append(
            $('<h5 class="mt-4 mb-0"></h5>').append(
                $('<strong class="text-uppercase" style="color: #e91327; padding-bottom: 0;"></strong>').text(data.title)
            )
        )
        .append($('<p class="m-0 pt-3"></p>').text(data.description));

    var $dot = $('<li data-target="#client_slider"></li>').attr("data-slide-to", index);

    if (index === 0) {
        $item.addClass("active");
        $dot.addClass("active");
    }
    $inner.append($item);
    $indicators.append($dot);

    if (index + 1 > 1) {
        $slider.find(".testi-arrow").removeClass("d-none");
    }

    $("html,body").animate({scrollTop: $("#testi").offset().top - 65}, 800).promise().done(function () {
        if (index > 0) {
            $slider.carousel(index);
        }
    });
}

// телефон: оставляем только цифры, пробелы, + - ( )
$("#number").on("input", function () {
    var cleaned = this.value.replace(/[^0-9+\s\-()]/g, "");
    if (cleaned !== this.value) {
        this.value = cleaned;
    }
});

// выбор фото: показываем превью и имя файла
var PHOTO_TEXT = "Your Photo (optional)";
var photoPreviewUrl = null;

$("#photo").on("change", function () {
    var file = this.files && this.files[0];
    if (file && file.size > 5 * 1024 * 1024) {
        this.value = "";
        file = null;
        submitMSG(false, "Photo must be smaller than 5 MB.");
    }
    showPhoto(file);
});

function showPhoto(file){
    var $preview = $(".photo-upload-preview");
    if (photoPreviewUrl) {
        URL.revokeObjectURL(photoPreviewUrl);
        photoPreviewUrl = null;
    }
    if (file) {
        photoPreviewUrl = URL.createObjectURL(file);
        $preview.addClass("has-photo").css("background-image", "url('" + photoPreviewUrl + "')");
        $(".photo-upload-text").text(file.name);
    } else {
        $preview.removeClass("has-photo").css("background-image", "");
        $(".photo-upload-text").text(PHOTO_TEXT);
    }
}


function formSuccess(){
    $("#contactForm")[0].reset();
    showPhoto(null);
    submitMSG(true, "Thank you! Your message was sent successfully.");
}


function formError(){
    $("#contactForm").removeClass().addClass('shake animated').one('webkitAnimationEnd mozAnimationEnd MSAnimationEnd oanimationend animationend', function(){
        $(this).removeClass();
    });
}

function submitMSG(valid, msg){
    if(valid){
        var msgClasses = "h3 text-center tada animated text-success";
    } else {
        var msgClasses = "h3 text-center text-danger";
    }
    $("#msgSubmit").removeClass().addClass(msgClasses).text(msg);
}
