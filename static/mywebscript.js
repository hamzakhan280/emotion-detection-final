let RunSentimentAnalysis = () => {
    let textToAnalyze = document.getElementById("textToAnalyze").value.trim();

    // Handle blank input before sending request
    if (textToAnalyze === "") {
        document.getElementById("system_response").innerHTML = 
            "<span style='color:red;'>Invalid text! Please try again!</span>";
        return;
    }

    // Create XMLHttpRequest
    let xhttp = new XMLHttpRequest();

    xhttp.onreadystatechange = function() {
        if (this.readyState === 4) {
            if (this.status === 200) {
                // Display the response text returned by Flask
                document.getElementById("system_response").innerHTML = xhttp.responseText;
            } else {
                // Handle any server-side errors (like 400 or 500)
                document.getElementById("system_response").innerHTML = 
                    "<span style='color:red;'>Error: Unable to process request. Please try again!</span>";
            }
        }
    };
<<<<<<< HEAD
    xhttp.open("GET", "emotionDetector?textToAnalyze=" + encodeURIComponent(textToAnalyze), true);
=======

    // Send GET request to Flask server
    xhttp.open("GET", "/emotionDetector?textToAnalyze=" + encodeURIComponent(textToAnalyze), true);
>>>>>>> 4da1e83 (Local updates before pulling remote changes)
    xhttp.send();
};
