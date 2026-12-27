
import os
import json
import re


GEMINI_MODEL = "gemini-3.5-flash-lite"


# ==========================================================
# COURSE LANGUAGE MAPPING
# ==========================================================

COURSE_LANGUAGES = {
    "python": "Python",
    "java": "Java",
    "dsa": "Java",
    "c": "C",
    "cpp": "C++",
    "html": "HTML",
    "css": "CSS",
    "javascript": "JavaScript",
    "react": "React with JavaScript and JSX",
    "sql": "SQL",
    "dbms": "SQL and database concepts",
    "ai_ml": "Python with machine learning concepts",
    "data_science": "Python with data science libraries",
    "git": "Git commands",
    "os": "Operating Systems concepts, Linux commands and pseudocode",
    "computer_networks": "Networking concepts, commands and protocols",
    "mathematics": "Mathematical formulas and worked calculations",
    "science": "Scientific concepts, formulas and experiments"
}


# ==========================================================
# GEMINI AI LESSON GENERATOR
# ==========================================================

def generate_lesson_with_ai(course, lesson, lesson_number):

    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    from google import genai

    client = genai.Client(api_key=api_key)

    course_id = str(
        course.get("id", "")
    ).lower()

    course_name = course.get("name", "General Learning")

    language = COURSE_LANGUAGES.get(
        course_id,
        course_name
    )

    title = lesson["title"]
    module = lesson["module"]
    category = course.get("category", "General")

    prompt = f"""
You are an expert subject teacher and professional curriculum designer
working inside LearnQuest AI.

Create one complete, detailed lesson for the selected course.

COURSE: {course_name}
COURSE ID: {course_id}
CATEGORY: {category}
MODULE: {module}
TOPIC: {title}
LESSON NUMBER: {lesson_number}
TOTAL COURSE TOPICS: {sum(len(topics) for _, topics in course.get("modules", []))}

IMPORTANT SUBJECT RULE:

The selected course determines the language and examples.

Use this subject language:
{language}

Examples:
- Python course: Python code.
- Java course: Java code.
- C course: C code.
- C++ course: C++ code.
- HTML course: HTML code.
- CSS course: CSS code.
- JavaScript course: JavaScript code.
- React course: React JSX code.
- SQL course: SQL queries.
- DBMS course: database concepts and SQL where relevant.
- DSA course: Java code with algorithm explanation.
- AI/ML course: Python and relevant ML libraries.
- Data Science course: Python and data science libraries.
- Git course: actual Git commands.
- Operating Systems: OS concepts, Linux commands or pseudocode.
- Computer Networks: networking concepts, commands and protocols.
- Mathematics: formulas and worked calculations.
- Science: scientific formulas, concepts and experiments.

NEVER use Python print() as a generic example for every course.
NEVER give unrelated programming language examples.
For theory subjects, give relevant formulas, commands, algorithms or practical demonstrations.

LESSON REQUIREMENTS:

Explain the selected topic at the correct level based on its position
in the course syllabus. Start with beginner-friendly fundamentals and
gradually introduce intermediate and advanced understanding when relevant.

Return these sections:

1. overview:
A clear introduction to the topic in simple English.

2. definition:
A detailed but easy-to-understand definition.

3. why_learn:
Why this topic is important and where it is useful.

4. how_it_works:
Explain the internal working step by step.

5. syntax:
Correct syntax, structure, formula or command.
For theory topics, explain the relevant structure or formula.

6. real_world:
A practical real-world application with a specific example.

7. code:
A complete, runnable, subject-specific example.
For non-programming topics, provide a relevant demonstration,
formula, command or pseudocode.

8. output:
Show the expected output or result.
For HTML/CSS/React, describe the visible result if necessary.
For mathematics, show the calculated result.
For theory topics, show the expected observation.

9. code_explanation:
A JSON array of clear line-by-line or step-by-step explanations.

10. steps:
A JSON array of 4 to 7 learning steps.

11. common_mistakes:
A JSON array of common beginner mistakes and how to avoid them.

12. key_points:
A JSON array of important points to remember.

13. practice:
A practical task for the learner to complete independently.

14. difficulty:
Choose Beginner, Intermediate or Advanced based on the topic.

RULES:
- Use simple, clear English.
- Explain technical terms.
- Be accurate and technically correct.
- Give meaningful examples, not placeholder code.
- Code must match the selected course.
- Avoid repeating the same explanation for different topics.
- Do not skip important concepts.
- Keep code complete and readable.
- Do not include Markdown code fences inside the JSON code field.
- Return ONLY valid JSON. No introduction or extra text.

REQUIRED JSON FORMAT:

{{
    "overview": "Introduction",
    "definition": "Definition",
    "why_learn": "Importance",
    "how_it_works": "Working explanation",
    "syntax": "Syntax or formula",
    "real_world": "Real-world example",
    "code": "Complete subject-specific code",
    "output": "Expected output",
    "code_explanation": [
        "Explanation of the first important line or step",
        "Explanation of the next line or step"
    ],
    "steps": [
        "Step 1",
        "Step 2",
        "Step 3",
        "Step 4"
    ],
    "common_mistakes": [
        "Mistake and how to avoid it"
    ],
    "key_points": [
        "Important point"
    ],
    "practice": "Practical challenge",
    "difficulty": "Beginner"
}}
"""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    response_text = (response.text or "").strip()

    if not response_text:
        raise ValueError("Gemini returned an empty lesson.")

    # Remove Markdown fences if Gemini includes them.
    response_text = re.sub(
        r"^```(?:json)?\s*",
        "",
        response_text,
        flags=re.IGNORECASE
    )

    response_text = re.sub(
        r"\s*```$",
        "",
        response_text
    ).strip()

    start = response_text.find("{")
    end = response_text.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("Invalid Gemini lesson response.")

    data = json.loads(
        response_text[start:end + 1]
    )

    if not isinstance(data, dict):
        raise ValueError("Lesson response must be a JSON object.")

    return data


# ==========================================================
# SUBJECT-SPECIFIC FALLBACK LESSON
# ==========================================================

def build_fallback_lesson(course, lesson):

    course_id = str(
        course.get("id", "")
    ).lower()

    course_name = course.get("name", "General Learning")
    title = lesson["title"]

    examples = {

        "python": (
            "Python is used in automation, web applications, data analysis and AI.",
            f"# Example: {title}\n\nname = 'Student'\nscore = 85\n\nif score >= 50:\n    print('Pass')\nelse:\n    print('Try again')",
            "Pass"
        ),

        "java": (
            "Java is used in banking systems, enterprise software and Android applications.",
            f"public class Main {{\n    public static void main(String[] args) {{\n        String topic = \"{title}\";\n        int score = 85;\n\n        if (score >= 50) {{\n            System.out.println(topic + \" - Pass\");\n        }}\n    }}\n}}",
            f"{title} - Pass"
        ),

        "dsa": (
            "Data structures and algorithms are used in search engines, applications and efficient software.",
            "public class Main {\n    public static void main(String[] args) {\n        int[] numbers = {10, 20, 30, 40, 50};\n        int target = 30;\n\n        for (int i = 0; i < numbers.length; i++) {\n            if (numbers[i] == target) {\n                System.out.println(\"Found at index: \" + i);\n                break;\n            }\n        }\n    }\n}",
            "Found at index: 2"
        ),

        "c": (
            "C is used in operating systems, embedded systems and performance-critical software.",
            f"#include <stdio.h>\n\nint main() {{\n    int value = 25;\n    printf(\"Topic: {title}\\n\");\n    printf(\"Value: %d\\n\", value);\n    return 0;\n}}",
            f"Topic: {title}\nValue: 25"
        ),

        "cpp": (
            "C++ is used in game development, simulations and high-performance applications.",
            f"#include <iostream>\nusing namespace std;\n\nint main() {{\n    int value = 25;\n    cout << \"Topic: {title}\" << endl;\n    cout << \"Value: \" << value << endl;\n    return 0;\n}}",
            f"Topic: {title}\nValue: 25"
        ),

        "html": (
            "HTML structures webpages using headings, paragraphs, links, forms and other elements.",
            f"<!DOCTYPE html>\n<html>\n<head>\n    <title>{title}</title>\n</head>\n<body>\n    <h1>LearnQuest AI</h1>\n    <p>Learning {title}</p>\n    <button>Explore</button>\n</body>\n</html>",
            "A webpage displaying a heading, paragraph and button."
        ),

        "css": (
            "CSS styles websites by controlling colors, spacing, layouts and responsive design.",
            f".lesson-card {{\n    background-color: #f5f3eb;\n    padding: 24px;\n    border-radius: 12px;\n    display: flex;\n    gap: 16px;\n}}\n\n.lesson-card h2 {{\n    color: #244c3c;\n}}",
            "A styled lesson card with spacing, rounded corners and a green heading."
        ),

        "javascript": (
            "JavaScript makes websites interactive through events, functions and DOM manipulation.",
            f"const topic = \"{title}\";\nconst button = document.querySelector(\"#learnButton\");\n\nbutton.addEventListener(\"click\", function() {{\n    document.querySelector(\"#message\").textContent =\n        \"Learning \" + topic;\n}});",
            "Clicking the button updates the webpage message."
        ),

        "react": (
            "React is used to build reusable and interactive user interface components.",
            f"function LessonCard() {{\n    const topic = \"{title}\";\n\n    return (\n        <div className=\"lesson-card\">\n            <h2>LearnQuest AI</h2>\n            <p>Learning {{topic}}</p>\n            <button>Start Learning</button>\n        </div>\n    );\n}}\n\nexport default LessonCard;",
            "A React component displaying a lesson card and a button."
        ),

        "sql": (
            "SQL is used to store, retrieve, update and manage information in relational databases.",
            f"SELECT student_id, student_name\nFROM Students\nWHERE student_id IS NOT NULL;",
            "Returns student records that have a valid student ID."
        ),

        "dbms": (
            "Database Management Systems organize data and support secure data retrieval and updates.",
            "CREATE TABLE Students (\n    student_id INT PRIMARY KEY,\n    student_name VARCHAR(100),\n    department VARCHAR(50)\n);\n\nINSERT INTO Students\nVALUES (1, 'Student One', 'CSE');\n\nSELECT * FROM Students;",
            "Creates a Students table, inserts a record and retrieves the stored record."
        ),

        "ai_ml": (
            "AI and Machine Learning are used in recommendation systems, prediction and intelligent applications.",
            "from sklearn.tree import DecisionTreeClassifier\n\n# Example training data\nX = [[1], [2], [3], [4]]\ny = [0, 0, 1, 1]\n\nmodel = DecisionTreeClassifier(random_state=42)\nmodel.fit(X, y)\n\nprediction = model.predict([[3]])\nprint(prediction[0])",
            "1"
        ),

        "data_science": (
            "Data Science is used to analyze information and discover patterns that support decisions.",
            "import pandas as pd\n\ndata = {\n    'product': ['Laptop', 'Mouse', 'Keyboard'],\n    'sales': [50000, 5000, 8000]\n}\n\ndf = pd.DataFrame(data)\nprint(df)\nprint('Total sales:', df['sales'].sum())",
            "A table showing three products and their sales.\nTotal sales: 63000"
        ),

        "git": (
            "Git tracks project changes and helps developers collaborate safely.",
            "git status\ngit add .\ngit commit -m \"Save lesson changes\"\ngit log -1",
            "Shows the current repository status and saves the staged changes as a commit."
        ),

        "os": (
            "Operating Systems manage processes, memory, files and hardware resources.",
            "# Linux commands to inspect running processes\nps\n\n# Display memory information\nfree -h\n\n# Display current directory\npwd",
            "Displays running processes, memory usage and the current directory."
        ),

        "computer_networks": (
            "Computer Networks allow devices to exchange information using communication protocols.",
            "# Check network connectivity\nping example.com\n\n# Display network configuration\nipconfig",
            "Displays connectivity responses and the computer's network configuration."
        ),

        "mathematics": (
            "Mathematics is used in engineering, programming, finance and scientific problem-solving.",
            "Given:\nA = 10\nB = 5\n\nAddition = A + B\nSubtraction = A - B\nMultiplication = A * B\nDivision = A / B",
            "Addition = 15\nSubtraction = 5\nMultiplication = 50\nDivision = 2"
        ),

        "science": (
            "Scientific principles explain natural phenomena and support engineering and technology.",
            "Formula: Speed = Distance / Time\n\nDistance = 100 metres\nTime = 20 seconds\n\nSpeed = 100 / 20",
            "Speed = 5 metres per second"
        )
    }

    real_world, code, output = examples.get(
        course_id,
        (
            f"{course_name} concepts are used in practical applications and problem-solving.",
            f"Topic: {title}\n\nStudy the concept, identify its important parts, and apply it to a practical example.",
            f"Basic demonstration of {title}."
        )
    )

    return {
        "overview": (
            f"This lesson introduces {title} in {course_name}. "
            f"You will understand its meaning, purpose and practical use."
        ),
        "definition": (
            f"{title} is an important concept in {course_name}. "
            "It helps learners understand the subject and apply its principles."
        ),
        "why_learn": (
            f"Learning {title} helps you build a strong foundation in "
            f"{course_name} and understand how the concept is used in practice."
        ),
        "how_it_works": (
            f"Start by understanding the main idea of {title}. "
            "Identify its important parts, understand how they work together, "
            "and apply the concept to a small practical problem."
        ),
        "syntax": (
            "Refer to the practical example below for the basic structure. "
            "The exact syntax depends on the selected topic."
        ),
        "real_world": real_world,
        "code": code,
        "output": output,
        "code_explanation": [
            f"The example demonstrates the basic idea of {title}.",
            "Observe the important statements, values and structure.",
            "Run or apply the example and compare the result."
        ],
        "steps": [
            f"Understand the definition and purpose of {title}.",
            "Identify the important terms and components.",
            "Study the syntax, formula or structure.",
            "Follow the practical example carefully.",
            "Observe the expected result.",
            "Try changing the example and understand the difference."
        ],
        "common_mistakes": [
            "Memorizing syntax without understanding the concept.",
            "Ignoring small details such as data types, order or conditions.",
            "Not testing the example with different inputs."
        ],
        "key_points": [
            f"{title} is an important topic in {course_name}.",
            "Understand the concept before memorizing its syntax.",
            "Practice with different examples to improve understanding."
        ],
        "practice": (
            f"Create your own practical example using {title}. "
            "Write down the steps, test your example and explain the result."
        ),
        "difficulty": "Beginner"
    }


# ==========================================================
# NORMALIZE AI LESSON DATA
# ==========================================================

def normalize_lesson(data, course, lesson, lesson_number):

    title = lesson["title"]

    def get_text(key, fallback):
        value = data.get(key, fallback)

        if isinstance(value, (str, int, float)):
            return str(value).strip() or fallback

        return fallback

    def get_list(key, fallback):
        value = data.get(key, fallback)

        if not isinstance(value, list):
            return fallback

        cleaned = [
            str(item).strip()
            for item in value
            if str(item).strip()
        ]

        return cleaned or fallback

    fallback = build_fallback_lesson(course, lesson)

    return {
        "title": title,
        "course_name": course.get("name", ""),
        "category": course.get("category", ""),
        "module": lesson["module"],
        "lesson_number": lesson_number,
        "total_lessons": sum(
            len(topics)
            for _, topics in course.get("modules", [])
        ),
        "overview": get_text(
            "overview", fallback["overview"]
        ),
        "definition": get_text(
            "definition", fallback["definition"]
        ),
        "why_learn": get_text(
            "why_learn", fallback["why_learn"]
        ),
        "how_it_works": get_text(
            "how_it_works", fallback["how_it_works"]
        ),
        "syntax": get_text(
            "syntax", fallback["syntax"]
        ),
        "real_world": get_text(
            "real_world", fallback["real_world"]
        ),
        "code": get_text(
            "code", fallback["code"]
        ),
        "output": get_text(
            "output", fallback["output"]
        ),
        "code_explanation": get_list(
            "code_explanation",
            fallback["code_explanation"]
        ),
        "steps": get_list(
            "steps", fallback["steps"]
        ),
        "common_mistakes": get_list(
            "common_mistakes",
            fallback["common_mistakes"]
        ),
        "key_points": get_list(
            "key_points", fallback["key_points"]
        ),
        "practice": get_text(
            "practice", fallback["practice"]
        ),
        "difficulty": get_text(
            "difficulty", fallback["difficulty"]
        )
    }


# ==========================================================
# MAIN LESSON BUILDER
# ==========================================================

# ==========================================================
# MAIN LESSON BUILDER
# ==========================================================

def build_lesson(course, lesson, lesson_number):

    course = dict(course)

    # Find the course ID from course_catalog.py
    for course_id, course_data in get_all_courses().items():

        if course_data.get("name") == course.get("name"):
            course["id"] = course_id
            break

    fallback = build_fallback_lesson(
        course,
        lesson
    )

    try:

        ai_data = generate_lesson_with_ai(
            course,
            lesson,
            lesson_number
        )

        if not isinstance(ai_data, dict):
            raise ValueError("Invalid AI lesson format.")

        return normalize_lesson(
            ai_data,
            course,
            lesson,
            lesson_number
        )

    except Exception as error:

        print("AI Lesson Generation Error:", error)

        print("Using subject-specific fallback lesson.")

        return normalize_lesson(
            fallback,
            course,
            lesson,
            lesson_number
        )