
from challenge_data import (
    get_challenge_topic_names,
    get_challenge_topic,
    get_challenge_questions
)

from course_catalog import (
    get_all_courses,
    get_course,
    get_all_lessons,
    get_module_count
)

from course_content import build_lesson

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, jsonify, session
)

from flask_login import (
    LoginManager, login_user, logout_user,
    login_required, current_user
)

from dotenv import load_dotenv
from config import Config

from models import (
    db, User, QuizAttempt, Revision, Activity
)

from learning_data import (
    TOPICS,
    get_topic_names,
    get_topic,
    get_all_questions,
    get_all_concepts
)

import os
import json
import requests


# ==================================================
# CONFIGURATION
# ==================================================

load_dotenv()

GEMINI_MODEL = "gemini-3.5-flash-lite"

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)


from ai_tutor import ai_tutor_bp
app.register_blueprint(ai_tutor_bp)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


# ==================================================
# LOGIN MANAGER
# ==================================================

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# ==================================================
# GEMINI AI HELPER
# ==================================================

def generate_ai_response(prompt):

    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    from google import genai

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text


# ==================================================
# MEMORY CHALLENGE AI QUESTION GENERATOR
# ==================================================

def generate_challenge_questions(
    topic_name,
    difficulty,
    previous_questions=None
):

    previous_questions = previous_questions or []

    previous_text = "\n".join(
        f"- {question}"
        for question in previous_questions[-40:]
    )

    prompt = f"""
You are an expert teacher creating questions for LearnQuest AI.

Generate exactly 10 new multiple-choice questions.

TOPIC: {topic_name}
DIFFICULTY: {difficulty}

Difficulty guidelines:

BEGINNER:
- Basic definitions.
- Simple concepts.
- Easy examples.

INTERMEDIATE:
- Practical understanding.
- Application-based questions.
- Logical thinking.

ADVANCED:
- Deep technical concepts.
- Complex problem solving.
- Real-world applications.

RULES:
1. Every question must belong to the selected topic.
2. Each question must have exactly four options.
3. Only one option must be correct.
4. The answer must exactly match one of the four options.
5. Give a useful explanation for every answer.
6. Avoid repeating the previous questions.
7. Use clear and simple English.
8. Do not generate ambiguous questions.

PREVIOUSLY USED QUESTIONS:
{previous_text}

Return ONLY a valid JSON array.

Required format:

[
  {{
    "question": "Question text?",
    "options": [
      "Option A",
      "Option B",
      "Option C",
      "Option D"
    ],
    "answer": "Option B",
    "explanation": "Explanation of the correct answer."
  }}
]
"""

    response_text = generate_ai_response(prompt).strip()

    if response_text.startswith("```"):
        response_text = response_text.replace(
            "```json", "", 1
        )
        response_text = response_text.replace(
            "```", ""
        ).strip()

    start = response_text.find("[")
    end = response_text.rfind("]")

    if start == -1 or end == -1:
        raise ValueError("Invalid AI question response.")

    generated = json.loads(
        response_text[start:end + 1]
    )

    if not isinstance(generated, list):
        raise ValueError("Invalid question list.")

    previous_set = {
        str(q).strip().lower()
        for q in previous_questions
    }

    valid_questions = []

    for item in generated:

        if not isinstance(item, dict):
            continue

        question = str(
            item.get("question", "")
        ).strip()

        options = item.get("options", [])

        answer = str(
            item.get("answer", "")
        ).strip()

        explanation = str(
            item.get("explanation", "")
        ).strip()

        if not question:
            continue

        if not isinstance(options, list):
            continue

        options = [
            str(option).strip()
            for option in options
            if str(option).strip()
        ]

        if len(options) != 4:
            continue

        if len(set(options)) != 4:
            continue

        if answer not in options:
            continue

        if not explanation:
            continue

        if question.lower() in previous_set:
            continue

        valid_questions.append({
            "question": question,
            "options": options,
            "answer": answer,
            "explanation": explanation
        })

        previous_set.add(question.lower())

        if len(valid_questions) == 10:
            break

    if len(valid_questions) < 5:
        raise ValueError(
            "Gemini did not generate enough valid questions."
        )

    return valid_questions


# ==================================================
# MEMORY CHALLENGE DIFFICULTY
# ==================================================

def get_challenge_difficulty(batch_number):

    if batch_number <= 2:
        return "Beginner"

    if batch_number <= 4:
        return "Intermediate"

    return "Advanced"


# ==================================================
# HOME
# ==================================================

@app.route("/")
def home():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


@app.route("/health")
def health():

    return {
        "status": "LearnQuest AI is running!"
    }


# ==================================================
# REGISTER
# ==================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        username = request.form.get(
            "username", ""
        ).strip()

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        if not username or not email or not password:

            flash(
                "Please fill in all fields.",
                "error"
            )

            return render_template(
                "auth.html",
                mode="register"
            )

        if len(username) < 3:

            flash(
                "Username must contain at least 3 characters.",
                "error"
            )

            return render_template(
                "auth.html",
                mode="register"
            )

        if len(password) < 8:

            flash(
                "Password must contain at least 8 characters.",
                "error"
            )

            return render_template(
                "auth.html",
                mode="register"
            )

        existing_email = User.query.filter_by(
            email=email
        ).first()

        if existing_email:

            flash(
                "This email is already registered. Please login.",
                "error"
            )

            return render_template(
                "auth.html",
                mode="register"
            )

        existing_username = User.query.filter_by(
            username=username
        ).first()

        if existing_username:

            flash(
                "This username is already taken. Choose another one.",
                "error"
            )

            return render_template(
                "auth.html",
                mode="register"
            )

        try:

            user = User(
                username=username,
                email=email
            )

            user.set_password(password)

            db.session.add(user)
            db.session.commit()

            login_user(user)

            flash(
                f"Welcome to LearnQuest AI, {user.username}!",
                "success"
            )

            return redirect(url_for("dashboard"))

        except Exception as error:

            db.session.rollback()

            print("Registration Error:", error)

            flash(
                "Account creation failed. Please try again.",
                "error"
            )

    return render_template(
        "auth.html",
        mode="register"
    )


# ==================================================
# LOGIN
# ==================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        user = User.query.filter_by(
            email=email
        ).first()

        if user and user.check_password(password):

            login_user(user)

            flash(
                f"Welcome back, {user.username}!",
                "success"
            )

            return redirect(url_for("dashboard"))

        flash(
            "Invalid email or password.",
            "error"
        )

    return render_template(
        "auth.html",
        mode="login"
    )


# ==================================================
# LOGOUT
# ==================================================

@app.route("/logout")
@login_required
def logout():

    logout_user()

    session.clear()

    flash(
        "You have been logged out successfully!",
        "success"
    )

    return redirect(url_for("login"))


# ==================================================
# DASHBOARD
# ==================================================

@app.route("/dashboard")
@login_required
def dashboard():

    topics = get_topic_names()

    activities = Activity.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Activity.created_at.desc()
    ).limit(8).all()

    return render_template(
        "dashboard.html",
        topics=topics,
        activities=activities
    )


# ==================================================
# LEARNING PATH
# ==================================================

@app.route("/learning-path")
@login_required
def learning_path():

    return redirect(url_for("all_courses"))


# ==================================================
# ALL COURSES
# ==================================================

@app.route("/all-courses")
@login_required
def all_courses():

    courses = get_all_courses()

    categories = sorted(
        set(
            course["category"]
            for course in courses.values()
        )
    )

    return render_template(
        "path.html",
        courses=courses,
        categories=categories,
        get_module_count=get_module_count
    )


# ==================================================
# CONCEPTS
# ==================================================

@app.route("/concepts")
@login_required
def concepts():

    topic_name = request.args.get(
        "topic", "Python"
    )

    topic = get_topic(topic_name)

    if not topic:

        flash(
            "Topic not found.",
            "error"
        )

        return redirect(url_for("all_courses"))

    return render_template(
        "concepts.html",
        topic_name=topic_name,
        topic=topic,
        concepts=get_all_concepts(topic_name)
    )


# ==================================================
# GEMINI AI CONCEPT EXPLAINER
# ==================================================

@app.route("/explain")
@login_required
def explain():

    topic_name = request.args.get(
        "topic", "Python"
    )

    concept_name = request.args.get(
        "concept", ""
    )

    topic = get_topic(topic_name)

    if not topic:
        return redirect(url_for("all_courses"))

    concepts_list = get_all_concepts(topic_name)

    selected = next(
        (
            item for item in concepts_list
            if item.get("name") == concept_name
        ),
        None
    )

    if not selected and concepts_list:
        selected = concepts_list[0]

    if not selected:
        return redirect(
            url_for("concepts", topic=topic_name)
        )

    explanation = selected.get(
        "content",
        selected.get(
            "description",
            "No explanation available."
        )
    )

    try:

        prompt = f"""
You are an expert programming teacher inside LearnQuest AI.

Explain the following concept to a beginner.

Topic: {topic_name}
Concept: {selected['name']}

Follow this structure:

1. Simple Definition
2. Why is it used?
3. How does it work?
4. Syntax
5. Simple working code example
6. Step-by-step code explanation
7. Real-world example
8. Common mistakes
9. Important points to remember

Rules:
- Use very simple English.
- Explain every technical term.
- Make the explanation beginner-friendly.
- Use properly formatted code examples.
- Avoid unnecessary complicated theory.
- Make the lesson detailed and useful.
"""

        ai_explanation = generate_ai_response(prompt)

        if ai_explanation:
            explanation = ai_explanation

    except Exception as error:

        print(
            "Gemini Concept Explanation Error:",
            error
        )

    return render_template(
        "explain.html",
        topic_name=topic_name,
        concept=selected,
        explanation=explanation
    )


# ==================================================
# REGULAR QUIZ
# ==================================================

@app.route("/quiz", methods=["GET", "POST"])
@login_required
def quiz():

    topic_name = request.args.get(
        "topic",
        request.form.get("topic", "Python")
    )

    questions = get_all_questions(topic_name)

    if not questions:

        flash(
            "No quiz questions available.",
            "error"
        )

        return redirect(url_for("all_courses"))

    if request.method == "POST":

        score = 0
        results = []

        for index, question in enumerate(questions):

            selected = request.form.get(
                f"q{index}", ""
            )

            answer = str(
                question.get("answer", "")
            )

            correct = selected == answer

            if correct:
                score += 1

            results.append({
                "question": question.get("question", ""),
                "selected": selected or "Not answered",
                "answer": answer,
                "explanation": question.get("explanation", ""),
                "correct": correct
            })

        total = len(questions)

        percentage = (
            round(score / total * 100)
            if total else 0
        )

        db.session.add(
            QuizAttempt(
                user_id=current_user.id,
                topic=topic_name,
                score=score,
                total_questions=total,
                percentage=percentage
            )
        )

        current_user.add_xp(score * 10)

        db.session.add(
            Activity(
                user_id=current_user.id,
                activity_type="Quiz",
                description=(
                    f"Completed {topic_name} quiz: {percentage}%"
                )
            )
        )

        topic_scores = dict(
            current_user.topic_scores or {}
        )

        topic_scores[topic_name] = max(
            topic_scores.get(topic_name, 0),
            percentage
        )

        current_user.topic_scores = topic_scores

        db.session.commit()

        message = (
            "Excellent work!"
            if percentage >= 80
            else "Good effort! Keep practicing."
            if percentage >= 50
            else "Keep learning. Try again!"
        )

        return render_template(
            "result.html",
            score=score,
            total=total,
            percentage=percentage,
            results=results,
            message=message
        )

    return render_template(
        "quiz.html",
        topic=topic_name,
        questions=questions
    )


# ==================================================
# MEMORY LAB
# ==================================================

@app.route("/memory-lab")
@login_required
def memory_lab():

    attempts = QuizAttempt.query.filter_by(
        user_id=current_user.id
    ).order_by(
        QuizAttempt.attempted_at.desc()
    ).all()

    total_attempts = len(attempts)

    average_score = round(
        sum(a.percentage for a in attempts) / total_attempts
    ) if total_attempts else 0

    weak_topics = {}

    for attempt in attempts:

        weak_topics[attempt.topic] = min(
            weak_topics.get(attempt.topic, 100),
            attempt.percentage
        )

    weak_topics = [
        {
            "name": name,
            "score": score
        }
        for name, score in weak_topics.items()
        if score < 70
    ]

    return render_template(
        "memory_lab.html",
        topics=get_topic_names(),
        challenge_topics=get_challenge_topic_names(),
        attempts=total_attempts,
        average_score=average_score,
        weak_topics=weak_topics,
        concepts_data={
            name: get_all_concepts(name)
            for name in get_topic_names()
        }
    )


# ==================================================
# MEMORY CHALLENGE TOPICS
# ==================================================

@app.route("/memory-challenge")
@login_required
def memory_challenge():

    topics = get_challenge_topic_names()

    challenge_data = {
        name: get_challenge_topic(name)
        for name in topics
    }

    return render_template(
        "memory_challenge_topics.html",
        topics=topics,
        challenge_data=challenge_data
    )


# ==================================================
# MEMORY CHALLENGE PLAY
# ==================================================

@app.route(
    "/memory-challenge/<topic_name>",
    methods=["GET", "POST"]
)
@login_required
def play_memory_challenge(topic_name):

    topic = get_challenge_topic(topic_name)

    if not topic:

        flash(
            "Challenge topic not found.",
            "error"
        )

        return redirect(url_for("memory_challenge"))

    challenge_key = (
        f"memory_challenge_{current_user.id}_{topic_name}"
    )

    progress = session.get(challenge_key, {})

    # --------------------------------------------------
    # RESET CHALLENGE
    # --------------------------------------------------

    if request.args.get("restart") == "1":

        progress = {
            "batch_number": 1,
            "questions": [],
            "used_questions": [],
            "cumulative_score": 0,
            "cumulative_questions": 0,
            "completed_batches": 0
        }

        session[challenge_key] = progress
        session.modified = True

        return redirect(
            url_for(
                "play_memory_challenge",
                topic_name=topic_name
            )
        )

    batch_number = request.args.get(
        "batch",
        progress.get("batch_number", 1),
        type=int
    )

    batch_number = max(1, batch_number)

    difficulty = get_challenge_difficulty(
        batch_number
    )

    # --------------------------------------------------
    # SUBMIT CHALLENGE
    # --------------------------------------------------

    if request.method == "POST":

        questions = progress.get("questions", [])

        if not questions:

            flash(
                "Your challenge session expired. Please start again.",
                "warning"
            )

            return redirect(
                url_for(
                    "play_memory_challenge",
                    topic_name=topic_name
                )
            )

        score = 0
        results = []

        for index, question in enumerate(questions):

            selected = request.form.get(
                f"q{index}", ""
            )

            correct_answer = str(
                question.get("answer", "")
            )

            is_correct = selected == correct_answer

            if is_correct:
                score += 1

            results.append({
                "question": question.get("question", ""),
                "selected": selected or "Not answered",
                "answer": correct_answer,
                "explanation": question.get("explanation", ""),
                "correct": is_correct
            })

        total = len(questions)

        percentage = (
            round(score / total * 100)
            if total else 0
        )

        # Save attempt.
        db.session.add(
            QuizAttempt(
                user_id=current_user.id,
                topic=topic_name,
                score=score,
                total_questions=total,
                percentage=percentage
            )
        )

        # Award XP.
        current_user.add_xp(score * 10)

        # Update topic performance.
        topic_scores = dict(
            current_user.topic_scores or {}
        )

        topic_scores[topic_name] = max(
            topic_scores.get(topic_name, 0),
            percentage
        )

        current_user.topic_scores = topic_scores

        # Record activity.
        db.session.add(
            Activity(
                user_id=current_user.id,
                activity_type="Memory Challenge",
                description=(
                    f"Completed {topic_name} "
                    f"Batch {batch_number}: {percentage}%"
                )
            )
        )

        db.session.commit()

        # Update progress.
        cumulative_score = (
            progress.get("cumulative_score", 0) + score
        )

        cumulative_questions = (
            progress.get("cumulative_questions", 0) + total
        )

        completed_batches = (
            progress.get("completed_batches", 0) + 1
        )

        used_questions = progress.get(
            "used_questions", []
        )

        used_questions.extend([
            q.get("question", "")
            for q in questions
        ])

        used_questions = used_questions[-40:]

        next_batch = batch_number + 1

        progress.update({
            "batch_number": next_batch,
            "questions": [],
            "used_questions": used_questions,
            "cumulative_score": cumulative_score,
            "cumulative_questions": cumulative_questions,
            "completed_batches": completed_batches
        })

        session[challenge_key] = progress
        session.modified = True

        message = (
            "Outstanding! You mastered this challenge!"
            if percentage >= 80
            else "Good effort! Keep practising!"
            if percentage >= 50
            else "Keep learning. You can do better next time!"
        )

        next_batch_url = url_for(
            "play_memory_challenge",
            topic_name=topic_name,
            batch=next_batch
        )

        return render_template(
            "memory_challenge_play.html",
            topic=topic,
            topic_name=topic_name,
            questions=questions,
            results=results,
            score=score,
            total=total,
            percentage=percentage,
            message=message,
            completed=True,
            difficulty=difficulty,
            batch_number=batch_number,
            cumulative_score=cumulative_score,
            cumulative_questions=cumulative_questions,
            total_batches_completed=completed_batches,
            next_batch_url=next_batch_url
        )

    # --------------------------------------------------
    # LOAD OR GENERATE QUESTION BATCH
    # --------------------------------------------------

    questions = progress.get("questions", [])

    stored_batch = progress.get("batch_number")

    if stored_batch != batch_number:
        questions = []

    if not questions:

        difficulty = get_challenge_difficulty(
            batch_number
        )

        used_questions = progress.get(
            "used_questions", []
        )

        try:

            questions = generate_challenge_questions(
                topic_name,
                difficulty,
                used_questions
            )

        except Exception as error:

            print(
                "Memory Challenge AI Error:",
                error
            )

            # Static questions are used only as the first-batch fallback.
            if batch_number == 1:

                questions = get_challenge_questions(
                    topic_name
                )

                if not questions:

                    flash(
                        "No starter questions are available for this topic.",
                        "error"
                    )

                    return redirect(
                        url_for("memory_challenge")
                    )

                flash(
                    "AI generation is unavailable. "
                    "Starter questions are being used for this batch.",
                    "warning"
                )

            else:

                flash(
                    "Unable to generate new AI questions right now. "
                    "Please try again.",
                    "error"
                )

                return redirect(
                    url_for(
                        "play_memory_challenge",
                        topic_name=topic_name,
                        batch=batch_number
                    )
                )

        progress["questions"] = questions
        progress["batch_number"] = batch_number

        session[challenge_key] = progress
        session.modified = True

    return render_template(
        "memory_challenge_play.html",
        topic=topic,
        topic_name=topic_name,
        questions=questions,
        completed=False,
        difficulty=difficulty,
        batch_number=batch_number,
        cumulative_score=progress.get(
            "cumulative_score", 0
        ),
        cumulative_questions=progress.get(
            "cumulative_questions", 0
        ),
        total_batches_completed=progress.get(
            "completed_batches", 0
        )
    )


# ==================================================
# PLAYGROUND
# ==================================================

@app.route("/playground")
@login_required
def playground():

    return render_template("playground.html")


# ==================================================
# ONLINECOMPILER CODE EXECUTION
# ==================================================

@app.route("/api/run-code", methods=["POST"])
@login_required
def run_code():

    data = request.get_json(silent=True) or {}

    source_code = data.get("code", "")
    language = data.get("language", "")
    stdin = data.get("stdin", "")

    if (
        not isinstance(source_code, str)
        or not source_code.strip()
    ):

        return jsonify({
            "success": False,
            "error": "Please enter your code."
        }), 400

    if len(source_code) > 20000:

        return jsonify({
            "success": False,
            "error": "Code is too long. Maximum allowed size is 20,000 characters."
        }), 400

    if not isinstance(stdin, str):

        return jsonify({
            "success": False,
            "error": "Invalid input data."
        }), 400

    if len(stdin) > 10000:

        return jsonify({
            "success": False,
            "error": "Input is too long. Maximum allowed size is 10,000 characters."
        }), 400

    compiler_ids = {
        "python": "python-3.14",
        "java": "openjdk-25",
        "c": "gcc-15",
        "cpp": "g++-15",
        "javascript": "nodejs-24"
    }

    compiler = compiler_ids.get(language)

    if not compiler:

        return jsonify({
            "success": False,
            "error": "Unsupported programming language."
        }), 400

    api_key = os.getenv(
        "ONLINECOMPILER_API_KEY", ""
    ).strip()

    if not api_key:

        return jsonify({
            "success": False,
            "error": (
                "OnlineCompiler API key is missing. "
                "Add ONLINECOMPILER_API_KEY to your .env file."
            )
        }), 500

    api_url = (
        "https://api.onlinecompiler.io/api/run-code-sync/"
    )

    payload = {
        "compiler": compiler,
        "code": source_code,
        "input": stdin,
        "time_limit": 20
    }

    headers = {
        "Authorization": api_key,
        "Content-Type": "application/json"
    }

    try:

        response = requests.post(
            api_url,
            json=payload,
            headers=headers,
            timeout=45
        )

        try:
            result = response.json()
        except ValueError:
            result = {}

        if response.status_code in (
            401, 403, 429, 503
        ):

            messages = {
                401: "OnlineCompiler API key is invalid. Check your .env file.",
                403: "API access denied. Check your account permissions.",
                429: "API usage limit reached. Please check your account.",
                503: "OnlineCompiler is temporarily busy. Please try again."
            }

            return jsonify({
                "success": False,
                "error": messages[response.status_code]
            }), response.status_code

        if not response.ok:

            print(
                "OnlineCompiler HTTP error:",
                response.status_code,
                response.text[:1000]
            )

            return jsonify({
                "success": False,
                "error": result.get(
                    "error",
                    f"Execution service returned HTTP {response.status_code}."
                )
            }), 502

        output = result.get("output") or ""
        error_output = result.get("error") or ""

        status = result.get("status", "unknown")
        exit_code = result.get("exit_code")

        combined_output = output.rstrip()

        if error_output:

            if combined_output:
                combined_output += "\n\n"

            combined_output += (
                "Error:\n" + error_output.rstrip()
            )

        if not combined_output:

            combined_output = (
                "Program completed with no output."
                if status == "success"
                else "Program finished without output."
            )

        successful = (
            status == "success"
            and exit_code == 0
        )

        return jsonify({
            "success": successful,
            "status": (
                "Completed"
                if successful
                else "Execution Error"
            ),
            "output": combined_output,
            "execution_time": result.get("time"),
            "total_time": result.get("total"),
            "memory": result.get("memory"),
            "exit_code": exit_code,
            "truncated": result.get("truncated", False)
        })

    except requests.Timeout:

        return jsonify({
            "success": False,
            "error": "Execution timed out. Please try again."
        }), 504

    except requests.RequestException as error:

        print(
            "OnlineCompiler connection error:",
            error
        )

        return jsonify({
            "success": False,
            "error": (
                "Unable to connect to OnlineCompiler. "
                "Check your internet connection."
            )
        }), 502

    except Exception as error:

        print(
            "Unexpected code execution error:",
            error
        )

        return jsonify({
            "success": False,
            "error": (
                "An unexpected error occurred while "
                "executing your program."
            )
        }), 500


# ==================================================
# PROFILE
# ==================================================

@app.route("/profile")
@login_required
def profile():

    return render_template("profile.html")


# ==================================================
# OLD REVISION ROUTES
# ==================================================

@app.route("/revision")
@login_required
def revision():

    return redirect(url_for("memory_lab"))


@app.route("/complete-revision/<int:revision_id>")
@login_required
def complete_revision(revision_id):

    return redirect(url_for("memory_lab"))


# ==================================================
# COURSE DETAIL
# ==================================================

@app.route("/course/<course_id>")
@login_required
def course_detail(course_id):

    course = get_course(course_id)

    if not course:

        flash(
            "Course not found.",
            "warning"
        )

        return redirect(url_for("all_courses"))

    lessons = get_all_lessons(course_id)

    return render_template(
        "course_detail.html",
        course=course,
        course_id=course_id,
        lessons=lessons,
        module_count=get_module_count(course)
    )


# ==================================================
# COURSE LESSON
# ==================================================

@app.route(
    "/course/<course_id>/lesson/<int:lesson_index>"
)
@login_required
def course_lesson(course_id, lesson_index):

    course = get_course(course_id)

    if not course:

        flash(
            "Course not found.",
            "warning"
        )

        return redirect(url_for("all_courses"))

    lessons = get_all_lessons(course_id)

    if (
        lesson_index < 0
        or lesson_index >= len(lessons)
    ):

        flash(
            "Lesson not found.",
            "warning"
        )

        return redirect(
            url_for(
                "course_detail",
                course_id=course_id
            )
        )

    lesson = build_lesson(
        course,
        lessons[lesson_index],
        lesson_index + 1
    )

    previous_lesson = (
        lesson_index - 1
        if lesson_index > 0
        else None
    )

    next_lesson = (
        lesson_index + 1
        if lesson_index < len(lessons) - 1
        else None
    )

    return render_template(
        "course_lesson.html",
        course=course,
        course_id=course_id,
        lesson=lesson,
        lesson_index=lesson_index,
        previous_lesson=previous_lesson,
        next_lesson=next_lesson
    )


# ==================================================
# ERROR HANDLER
# ==================================================

@app.errorhandler(404)
def page_not_found(error):

    return "Page not found", 404


# ==================================================
# RUN APPLICATION
# ==================================================

if __name__ == "__main__":

    os.makedirs("database", exist_ok=True)

    with app.app_context():
        db.create_all()

    app.run(debug=True)
