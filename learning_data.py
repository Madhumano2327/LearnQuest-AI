TOPICS = {
    "Python": {
        "category": "Programming",
        "level": "Beginner",
        "description": "Learn Python programming from the basics.",
        "concepts": [
            {
                "name": "Variables",
                "description": "Variables store information in a program.",
                "content": "A variable is a named storage location used to hold data.",
                "example": "name = 'Madhu'\nage = 20\nprint(name, age)"
            },
            {
                "name": "Data Types",
                "description": "Understand different types of data.",
                "content": "Python supports int, float, string, boolean and collection data types.",
                "example": "age = 20\nprice = 99.5\nname = 'Madhu'\nis_active = True"
            },
            {
                "name": "Conditions",
                "description": "Make decisions using if and else.",
                "content": "Conditional statements execute code based on whether a condition is true or false.",
                "example": "age = 18\nif age >= 18:\n    print('Eligible')\nelse:\n    print('Not eligible')"
            },
            {
                "name": "Loops",
                "description": "Repeat actions using loops.",
                "content": "Loops execute a block of code repeatedly.",
                "example": "for i in range(1, 6):\n    print(i)"
            },
            {
                "name": "Functions",
                "description": "Create reusable blocks of code.",
                "content": "Functions organize code into reusable blocks.",
                "example": "def greet(name):\n    return 'Hello ' + name\n\nprint(greet('Madhu'))"
            }
        ],
        "questions": [
            {
                "question": "Which keyword is used to define a function in Python?",
                "options": ["function", "def", "fun", "define"],
                "answer": "def",
                "explanation": "Python uses the def keyword to define functions."
            },
            {
                "question": "Which data type stores True or False?",
                "options": ["int", "str", "bool", "float"],
                "answer": "bool",
                "explanation": "Boolean data stores either True or False."
            },
            {
                "question": "Which symbol is used for comments in Python?",
                "options": ["//", "#", "/*", "--"],
                "answer": "#",
                "explanation": "The # symbol starts a single-line comment."
            },
            {
                "question": "What does range(5) generate?",
                "options": ["1 to 5", "0 to 4", "0 to 5", "1 to 4"],
                "answer": "0 to 4",
                "explanation": "range(5) generates numbers from 0 through 4."
            },
            {
                "question": "Which collection stores key-value pairs?",
                "options": ["List", "Tuple", "Dictionary", "Set"],
                "answer": "Dictionary",
                "explanation": "A dictionary stores data as key-value pairs."
            }
        ]
    },

    "Java": {
        "category": "Programming",
        "level": "Beginner",
        "description": "Explore object-oriented programming with Java.",
        "concepts": [
            {
                "name": "Variables",
                "description": "Store values using variables.",
                "content": "Variables are named memory locations used to store values.",
                "example": "int age = 20;\nString name = \"Madhu\";\nSystem.out.println(name);"
            },
            {
                "name": "Data Types",
                "description": "Learn Java primitive and reference types.",
                "content": "Java has primitive types such as int, char, boolean, double and reference types such as String.",
                "example": "int number = 10;\ndouble price = 25.5;\nchar grade = 'A';"
            },
            {
                "name": "Conditions",
                "description": "Control program decisions.",
                "content": "if, else if and else statements help a program make decisions.",
                "example": "int age = 20;\nif (age >= 18) {\n    System.out.println(\"Adult\");\n} else {\n    System.out.println(\"Minor\");\n}"
            },
            {
                "name": "Loops",
                "description": "Repeat a block of code.",
                "content": "Java provides for, while and do-while loops.",
                "example": "for (int i = 1; i <= 5; i++) {\n    System.out.println(i);\n}"
            },
            {
                "name": "Classes and Objects",
                "description": "Understand object-oriented programming.",
                "content": "A class is a blueprint. An object is an instance of a class.",
                "example": "class Student {\n    String name = \"Madhu\";\n}\n\nStudent s = new Student();\nSystem.out.println(s.name);"
            }
        ],
        "questions": [
            {
                "question": "Which method is the entry point of a Java program?",
                "options": ["start()", "main()", "run()", "init()"],
                "answer": "main()",
                "explanation": "Execution normally begins from the main method."
            },
            {
                "question": "Which keyword creates an object?",
                "options": ["class", "this", "new", "static"],
                "answer": "new",
                "explanation": "The new keyword creates an object."
            },
            {
                "question": "Which type stores true or false?",
                "options": ["int", "boolean", "char", "double"],
                "answer": "boolean",
                "explanation": "boolean stores true or false."
            },
            {
                "question": "Java is primarily which type of language?",
                "options": ["Object-oriented", "Markup", "Query", "Styling"],
                "answer": "Object-oriented",
                "explanation": "Java supports object-oriented programming."
            },
            {
                "question": "Which keyword is used for inheritance?",
                "options": ["implements", "extends", "inherits", "superclass"],
                "answer": "extends",
                "explanation": "The extends keyword is used for class inheritance."
            }
        ]
    },

    "Mathematics": {
        "category": "General Knowledge",
        "level": "Beginner",
        "description": "Build mathematical understanding step by step.",
        "concepts": [
            {
                "name": "Addition",
                "description": "Combine two or more numbers.",
                "content": "Addition combines quantities to find their total.",
                "example": "5 + 3 = 8"
            },
            {
                "name": "Subtraction",
                "description": "Find the difference between numbers.",
                "content": "Subtraction removes one quantity from another.",
                "example": "10 - 4 = 6"
            },
            {
                "name": "Multiplication",
                "description": "Learn repeated addition.",
                "content": "Multiplication is repeated addition of equal groups.",
                "example": "4 × 3 = 12"
            },
            {
                "name": "Division",
                "description": "Divide quantities into equal groups.",
                "content": "Division splits a number into equal parts.",
                "example": "20 ÷ 4 = 5"
            },
            {
                "name": "Percentage",
                "description": "Understand parts out of one hundred.",
                "content": "Percentage represents a value as a fraction of 100.",
                "example": "20% of 200 = (20 / 100) × 200 = 40"
            }
        ],
        "questions": [
            {
                "question": "What is 25 + 15?",
                "options": ["30", "35", "40", "45"],
                "answer": "40",
                "explanation": "25 + 15 = 40."
            },
            {
                "question": "What is 12 × 5?",
                "options": ["50", "55", "60", "65"],
                "answer": "60",
                "explanation": "12 multiplied by 5 equals 60."
            },
            {
                "question": "What is 100 divided by 4?",
                "options": ["20", "25", "30", "40"],
                "answer": "25",
                "explanation": "100 ÷ 4 = 25."
            },
            {
                "question": "What is 10% of 500?",
                "options": ["25", "40", "50", "100"],
                "answer": "50",
                "explanation": "(10 / 100) × 500 = 50."
            },
            {
                "question": "What is 9 squared?",
                "options": ["18", "27", "72", "81"],
                "answer": "81",
                "explanation": "9 × 9 = 81."
            }
        ]
    },

    "Science": {
        "category": "General Knowledge",
        "level": "Beginner",
        "description": "Explore fundamental scientific concepts.",
        "concepts": [
            {
                "name": "Matter",
                "description": "Understand solids, liquids and gases.",
                "content": "Matter is anything that has mass and occupies space.",
                "example": "Ice is a solid, water is a liquid and steam is a gas."
            },
            {
                "name": "Energy",
                "description": "Understand different forms of energy.",
                "content": "Energy is the ability to do work.",
                "example": "Light, heat, sound and electrical energy."
            },
            {
                "name": "Gravity",
                "description": "Learn about gravitational force.",
                "content": "Gravity is the attractive force between objects with mass.",
                "example": "An object falls toward Earth because of gravity."
            }
        ],
        "questions": [
            {
                "question": "Which planet do we live on?",
                "options": ["Mars", "Earth", "Venus", "Jupiter"],
                "answer": "Earth",
                "explanation": "Earth is the planet where humans live."
            },
            {
                "question": "What is the chemical formula of water?",
                "options": ["CO2", "O2", "H2O", "NaCl"],
                "answer": "H2O",
                "explanation": "A water molecule contains two hydrogen atoms and one oxygen atom."
            },
            {
                "question": "Which force pulls objects toward Earth?",
                "options": ["Friction", "Gravity", "Magnetism", "Pressure"],
                "answer": "Gravity",
                "explanation": "Gravity attracts objects toward Earth."
            }
        ]
    }
}


def get_topic_names():
    return list(TOPICS.keys())


def get_topic(topic_name):
    return TOPICS.get(topic_name)


def get_all_questions(topic_name):
    topic = get_topic(topic_name)
    if not topic:
        return []
    return topic.get("questions", [])


def get_all_concepts(topic_name):
    topic = get_topic(topic_name)
    if not topic:
        return []
    return topic.get("concepts", [])