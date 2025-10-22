<<<<<<< HEAD
# ===================== server.py =====================
from flask import Flask, request, render_template
=======
from flask import Flask, render_template, request
>>>>>>> 4da1e83 (Local updates before pulling remote changes)
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

<<<<<<< HEAD
@app.route("/emotionDetector", methods=["GET"])
def detect_emotion():
    text_to_analyze = request.args.get("textToAnalyze") or request.args.get("text")
    try:
        result = emotion_detector(text_to_analyze)
        if result["dominant_emotion"] is None:
            return "Invalid text! Please try again!"
        response_text = (
            f"For the given statement, the system response is "
            f"'anger': {result['anger']}, "
            f"'disgust': {result['disgust']}, "
            f"'fear': {result['fear']}, "
            f"'joy': {result['joy']} and "
            f"'sadness': {result['sadness']}. "
            f"The dominant emotion is {result['dominant_emotion']}."
            f" (Source: {result.get('source', 'unknown')})"
        )
        return response_text
    except Exception as e:
        return f"Error: {str(e)}"



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
=======
@app.route("/emotionDetector", methods=["POST"])
def emotion_detection():
    text_to_analyse = request.form['text']
    response = emotion_detector(text_to_analyse)

    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant = response['dominant_emotion']

    result_text = (
        f"For the given statement, the system response is "
        f"'anger': {anger}, 'disgust': {disgust}, 'fear': {fear}, "
        f"'joy': {joy} and 'sadness': {sadness}. "
        f"The dominant emotion is {dominant}."
    )

    return result_text

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
>>>>>>> 4da1e83 (Local updates before pulling remote changes)
