$(document).ready(function () {

    // ✅ DISPLAY MESSAGE
    eel.expose(DisplayMessage);
    function DisplayMessage(message) {

        try {
            $('.siri-message').textillate('stop');
        } catch (e) {}

        // ✅ Always update same element
        $(".siri-message").text(message);

        try {
            $('.siri-message').textillate('start');
        } catch (e) {}
    }

    // ✅ SHOW HOOD (IDLE STATE)
    eel.expose(ShowHood);
    function ShowHood() {

        $("#Oval").attr("hidden", false);
        $("#SiriWave").attr("hidden", true);

        try {
            $('.siri-message').textillate('stop');
        } catch (e) {}

        $(".siri-message").text("Click mic and speak...");

        try {
            $('.siri-message').textillate('start');
        } catch (e) {}
    }

    // ✅ SHOW SIRI (LISTENING STATE)
    eel.expose(ShowSiri);
    function ShowSiri() {

        $("#Oval").attr("hidden", true);
        $("#SiriWave").attr("hidden", false);

        try {
            $('.siri-message').textillate('stop');
        } catch (e) {}

        $(".siri-message").text("Listening...");

        try {
            $('.siri-message').textillate('start');
        } catch (e) {}
    }

});