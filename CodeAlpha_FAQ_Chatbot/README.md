# CodeAlpha FAQ Chatbot

## Project Overview
The College and University FAQ Chatbot is an AI-based chatbot developed using Python, Flask, NLTK and Machine Learning techniques. It helps students get answers to common college and university-related questions.

## Features
- Answers college admission-related questions.
- Provides information about fees and scholarships.
- Answers questions about courses and departments.
- Provides examination and attendance information.
- Gives information about library and placement assistance.
- Uses NLP text preprocessing with NLTK.
- Uses TF-IDF Vectorization and Cosine Similarity for question matching.
- Handles unrelated questions with a fallback response.
- Interactive web-based chat interface.

## Technologies Used
- Python
- Flask
- NLTK
- Scikit-learn
- HTML
- CSS
- JavaScript

## Installation

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create a virtual environment:

   `python -m venv venv`

4. Activate the environment:

   `.\venv\Scripts\Activate.ps1`

5. Install the required libraries:

   `pip install -r requirements.txt`

## Run the Application

Run this command:

`python app.py`

Open your browser and visit:

`http://127.0.0.1:5000`

## Project Structure

- `app.py` - Flask backend and FAQ matching logic.
- `requirements.txt` - Required Python libraries.
- `templates/index.html` - Chatbot webpage.
- `static/style.css` - Chatbot design.
- `static/script.js` - Chat functionality.

## NLP and Machine Learning
The chatbot uses NLTK for text tokenization and preprocessing. Scikit-learn's TF-IDF Vectorizer converts FAQ questions into numerical vectors. Cosine Similarity identifies the most relevant FAQ for the user's question.

## Testing
The chatbot was tested with admission, scholarship and unrelated questions. Relevant questions returned appropriate answers, while unrelated questions received a fallback response.

## Internship
Project developed as part of the CodeAlpha Artificial Intelligence Internship.