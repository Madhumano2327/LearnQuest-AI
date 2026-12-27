# LearnQuest AI – Intelligent Learning Platform

An AI-powered learning platform designed to make learning interactive, personalized, and engaging.

## About the Project

LearnQuest AI is an intelligent learning platform that helps students learn programming and technical concepts through structured courses, interactive activities, quizzes, memory challenges, and AI-powered assistance.

## Features

- **AI Assistant:** Ask questions about programming, technology, education, science, and general topics.
- **Interactive Courses:** Learn multiple programming languages and technical subjects.
- **Memory Lab:** Practice and strengthen knowledge retention.
- **Memory Challenges:** Test your understanding through interactive challenges.
- **Concept Playground:** Explore and practice technical concepts.
- **Learning Insights:** Track learning progress and performance.
- **Quiz System:** Evaluate knowledge through quizzes.
- **Revision System:** Review previously learned concepts.
- **User Authentication:** Secure registration and login.

## Technologies Used

- Python
- Flask
- SQLite
- SQLAlchemy
- HTML5
- CSS3
- JavaScript
- Google Gemini API
- Flask-Login

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Madhumano2327/LearnQuest-AI.git
   ```

2. Navigate to the project folder:

   ```bash
   cd LearnQuest-AI
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the environment (Windows):

   ```bash
   venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Create a `.env` file in the project root and configure your Gemini API key:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

7. Run the application:

   ```bash
   python app.py
   ```

8. Open your browser:

   `http://127.0.0.1:5000`

## Project Structure

```text
LearnQuest-AI/
│
├── app.py
├── ai_tutor.py
├── models.py
├── config.py
├── course_catalog.py
├── course_content.py
├── learning_data.py
├── challenge_data.py
├── requirements.txt
│
├── static/
│   ├── css/
│   └── js/
│
├── templates/
│
├── .gitignore
└── README.md
```

## AI Integration

LearnQuest AI integrates Google's Gemini API to provide intelligent conversational assistance and support users with their questions.

## Future Enhancements

- Personalized AI learning recommendations
- Advanced learning analytics
- More interactive coding exercises
- Additional learning resources

## Author

**Madhu Nisha**

Computer Science and Engineering

GitHub: [Madhumano2327](https://github.com/Madhumano2327)

---

*Learn smarter. Practice better. Grow continuously with LearnQuest AI.*
