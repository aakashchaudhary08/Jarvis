$(document).ready(function () {

    // Text animation
    $('.text').textillate({
        loop: true,
        sync: true,
        in: { effect: "bounceIn" },
        out: { effect: "bounceOut" }
    });

    // Siri Wave configuration
    var siriWave = new SiriWave({
        container: document.getElementById("siri-container"),
        width: 800,
        height: 200,
        style: "ios9",
        amplitude: 1,      // FIX: should be number, not string
        speed: 0.30,       // FIX: should be number
        autostart: true
    });

    // Siri message animation
    $('.siri-message').textillate({
        loop: true,
        sync: true,
        in: {
            effect: "fadeInUp"
        },
        out: {
            effect: "fadeOutUp"
        }
    });

    // Mic button click
    $("#MicBtn").click(async function () {

        await eel.playAssistantSound()();   // FIX: added () for eel call

        $("#Oval").attr("hidden", true);
        $("#SiriWave").attr("hidden", false);

        $(".siri-message li:first").text("Listening...");

        await eel.allCommands()();          // FIX: await + correct call
    });

    // Keyboard shortcut (Cmd/Ctrl + J)
    function doc_keyup(e) {
        if (e.key === 'j' && (e.metaKey || e.ctrlKey)) {

            eel.playAssistantSound()();

            $("#Oval").attr("hidden", true);
            $("#SiriWave").attr("hidden", false);

            eel.allCommands()();
        }
    }
    document.addEventListener('keyup', doc_keyup, false);

    // Play assistant with message
    async function PlayAssistant(message) {

    if (message.trim() !== "") {

        // 👉 Show SiriWave
        $("#Oval").attr("hidden", true);
        $("#SiriWave").attr("hidden", false);

        // 👉 Send text to Python
        await eel.allCommands(message)();

        // 👉 Reset UI
        $("#chatbox").val("");
        $("#MicBtn").attr("hidden", false);
        $("#SendBtn").attr("hidden", true);
    }
}

    // Toggle buttons
    function ShowHideButton(message) {
    if (message.trim() !== "") {
        $("#MicBtn").attr("hidden", true);   // ❌ hide mic
        $("#SendBtn").attr("hidden", false); // ✅ show send
    } else {
        $("#MicBtn").attr("hidden", false);  // ✅ show mic
        $("#SendBtn").attr("hidden", true);  // ❌ hide send
    }
}
    // Chatbox typing
    $("#chatbox").keyup(function () {
        let message = $(this).val();
        ShowHideButton(message);
    });

    // Send button click
    $("#SendBtn").click(function () {
        let message = $("#chatbox").val();
        PlayAssistant(message);
    });

    // Enter key press
    $("#chatbox").keypress(function (e) {
        if (e.which === 13) {   // FIX: strict check + no global var
            let message = $("#chatbox").val();
            PlayAssistant(message);
        }
    });

});