
from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.tokenize import TreebankWordTokenizer
import re

app = Flask(__name__)

# Download required NLTK data
nltk.download("punkt", quiet=True)

# College and University FAQs
faqs = [
    {
        "question": "How can I apply for admission?",
        "answer": "You can apply for admission through the university's official website by completing the online application form."
    },
    {
        "question": "What documents are required for admission?",
        "answer": "Commonly required documents include academic marksheets, identity proof, photographs and other documents specified by the university."
    },
    {
        "question": "How can I pay my college fees?",
        "answer": "You can usually pay college fees through the student portal using online payment methods or by following the university's fee payment instructions."
    },
    {
        "question": "Are scholarships available for students?",
        "answer": "Yes, many universities offer scholarships based on merit, financial need and eligibility criteria. Contact the scholarship department for details."
    },
    {
        "question": "Which courses are offered by the university?",
        "answer": "Universities may offer undergraduate, postgraduate and doctoral courses in engineering, management, science, arts and other fields. Check the official course catalogue."
    },
    {
        "question": "How can I check my examination schedule?",
        "answer": "You can check your examination schedule on the university website or student portal."
    },
    {
        "question": "What is the minimum attendance requirement?",
        "answer": "Attendance requirements vary by university and course. Please check your institution's academic regulations."
    },
    {
        "question": "Where is the college library located?",
        "answer": "The college library is generally located on campus. Check the campus map or contact the administration for its exact location."
    },
    {
        "question": "Does the university provide placement assistance?",
        "answer": "Many universities have a placement cell that helps students with career guidance, training and recruitment opportunities."
    },
    {
        "question": "How can I contact the college administration?",
        "answer": "You can contact the college administration through the official website, helpdesk or campus office."
    }
]

questions = [faq["question"] for faq in faqs]

vectorizer = TfidfVectorizer(stop_words="english")
question_vectors = vectorizer.fit_transform(questions)


def preprocess_text(text):
    text = text.lower()
    tokenizer = TreebankWordTokenizer()
    tokens = tokenizer.tokenize(text)
    tokens = [
        re.sub(r"[^a-z0-9]", "", token)
        for token in tokens
    ]
    tokens = [token for token in tokens if token]
    return " ".join(tokens)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip()

    if not user_message:
        return jsonify({"answer": "Please enter a question."})

    cleaned_message = preprocess_text(user_message)
    user_vector = vectorizer.transform([cleaned_message])

    similarities = cosine_similarity(user_vector, question_vectors)
    best_match_index = similarities.argmax()
    best_score = similarities[0][best_match_index]

    if best_score < 0.25:
        answer = "Sorry, I couldn't understand your question. Please ask about admissions, fees, courses, exams, attendance, library or placements."
    else:
        answer = faqs[best_match_index]["answer"]

    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True)
