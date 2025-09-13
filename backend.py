from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow cross-origin requests from frontend

# Suggestions based on mood
mood_suggestions = {
    "happy": [
        "Keep doing the activities that make you happy.",
        "Share your joy with friends and family.",
        "Take some time to relax and celebrate your achievements."
    ],
    "okay": [
        "Take a short walk outdoors.",
        "Listen to relaxing music.",
        "Try a breathing exercise."
    ],
    "sad": [
        "Talk to a friend or family member.",
        "Write down your thoughts.",
        "Do something creative like drawing or journaling."
    ],
    "stressed": [
        "Take breaks regularly.",
        "Prioritize tasks and stay organized.",
        "Practice deep breathing techniques."
    ],
    "anxious": [
        "Focus on slow and steady breathing.",
        "Limit screen time and caffeine intake.",
        "Connect with someone you trust."
    ],
    "tired": [
        "Ensure you get 7-8 hours of sleep.",
        "Take short naps when needed.",
        "Eat nutritious meals and stay hydrated."
    ],
    "angry": [
        "Count to ten before reacting.",
        "Take a few deep breaths to calm down.",
        "Engage in physical activities like jogging or stretching."
    ]
}

# Suggestions based on keywords in notes
note_keywords = {
    "sleep": [
        "Maintain a regular sleep schedule.",
        "Create a relaxing bedtime routine.",
        "Avoid caffeine before sleep."
    ],
    "exercise": [
        "Incorporate physical activity into your daily routine.",
        "Try light stretching or yoga exercises.",
        "Go for a walk to refresh your mind."
    ],
    "talk": [
        "Reach out to friends or family.",
        "Consider joining support groups.",
        "Speak with a counselor for guidance."
    ],
    "meditation": [
        "Practice mindfulness meditation for a few minutes daily.",
        "Focus on deep breathing to relax.",
        "Use guided meditation apps to help."
    ],
    "food": [
        "Eat balanced and nutritious meals.",
        "Stay hydrated throughout the day.",
        "Avoid skipping meals to maintain energy."
    ],
    "breathing": [
        "Practice deep breathing exercises to reduce stress.",
        "Try breathing techniques like 4-7-8 method.",
        "Inhale deeply and exhale slowly to calm yourself."
    ]
}

@app.route('/suggestions', methods=['POST'])
def get_suggestions():
    data = request.get_json()

    mood = data.get("mood", "").lower()
    notes = data.get("notes", "").lower()

    suggestions_set = set()

    # Add suggestions based on mood
    if mood in mood_suggestions:
        suggestions_set.update(mood_suggestions[mood])

    # Add suggestions based on keywords in notes
    for keyword, tips in note_keywords.items():
        if keyword in notes:
            suggestions_set.update(tips)

    return jsonify({
        "suggestions": list(suggestions_set)
    })

if __name__ == '__main__':
    app.run(debug=True)
