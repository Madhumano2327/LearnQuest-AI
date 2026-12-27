
def make_question(question, options, answer_index, explanation):
    return {
        "question": question,
        "options": list(options),
        "answer": options[answer_index],
        "explanation": explanation
    }


CHALLENGE_DATA = {
    "Python": {
        "category": "Programming",
        "level": "Beginner",
        "icon": "🐍",
        "questions": [
            ("Which keyword defines a function?", ("func", "def", "function", "define"), 1, "Python uses def to define functions."),
            ("What is the output of 2 ** 3?", ("5", "6", "8", "9"), 2, "The ** operator performs exponentiation."),
            ("Which data type stores True or False?", ("int", "str", "bool", "float"), 2, "bool represents True or False."),
            ("What does len() return?", ("Memory size", "Number of items", "Data type", "Index"), 1, "len() returns the number of items."),
            ("Which collection stores key-value pairs?", ("List", "Tuple", "Set", "Dictionary"), 3, "A dictionary stores key-value pairs.")
        ]
    },

    "Java": {
        "category": "Programming",
        "level": "Beginner",
        "icon": "☕",
        "questions": [
            ("Which method is the entry point of Java?", ("start()", "main()", "run()", "init()"), 1, "Java execution normally starts from main()."),
            ("Which keyword creates an object?", ("class", "this", "new", "static"), 2, "new creates an object."),
            ("Which type stores true or false?", ("int", "boolean", "char", "double"), 1, "boolean stores true or false."),
            ("Which keyword supports inheritance?", ("implements", "extends", "inherits", "super"), 1, "extends is used for class inheritance."),
            ("Which symbol ends a Java statement?", (":", ".", ";", ","), 2, "Java statements generally end with a semicolon.")
        ]
    },

    "Mathematics": {
        "category": "General Knowledge",
        "level": "Beginner",
        "icon": "➗",
        "questions": [
            ("What is 25 + 35?", ("50", "55", "60", "65"), 2, "25 + 35 = 60."),
            ("What is 12 × 8?", ("86", "96", "108", "88"), 1, "12 multiplied by 8 is 96."),
            ("What is 144 divided by 12?", ("10", "11", "12", "14"), 2, "144 ÷ 12 = 12."),
            ("What is 20% of 300?", ("30", "40", "50", "60"), 3, "20/100 × 300 = 60."),
            ("What is the square of 11?", ("111", "121", "131", "144"), 1, "11 × 11 = 121.")
        ]
    },

    "Science": {
        "category": "General Knowledge",
        "level": "Beginner",
        "icon": "🔬",
        "questions": [
            ("Which planet do we live on?", ("Mars", "Earth", "Venus", "Jupiter"), 1, "Earth is our home planet."),
            ("What is the chemical formula of water?", ("CO2", "O2", "H2O", "NaCl"), 2, "Water contains two hydrogen atoms and one oxygen atom."),
            ("Which force pulls objects toward Earth?", ("Friction", "Gravity", "Magnetism", "Pressure"), 1, "Gravity attracts objects toward Earth."),
            ("Which gas do plants absorb?", ("Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"), 2, "Plants absorb carbon dioxide during photosynthesis."),
            ("Which organ pumps blood?", ("Lungs", "Brain", "Heart", "Kidney"), 2, "The heart pumps blood throughout the body.")
        ]
    },

    "SQL": {
        "category": "Database",
        "level": "Beginner",
        "icon": "🗄️",
        "questions": [
            ("Which command retrieves data?", ("GET", "SELECT", "FETCH", "OPEN"), 1, "SELECT retrieves records from a table."),
            ("Which key uniquely identifies a row?", ("Foreign key", "Primary key", "Index", "Default key"), 1, "A primary key uniquely identifies each row."),
            ("Which clause filters rows?", ("ORDER BY", "GROUP BY", "WHERE", "JOIN"), 2, "WHERE filters rows based on a condition."),
            ("Which command removes a table?", ("DELETE", "REMOVE", "DROP", "CLEAR"), 2, "DROP TABLE removes a table structure."),
            ("Which function counts rows?", ("SUM()", "COUNT()", "TOTAL()", "NUMBER()"), 1, "COUNT() returns the number of rows or values.")
        ]
    },

    "HTML": {
        "category": "Web Development",
        "level": "Beginner",
        "icon": "🌐",
        "questions": [
            ("What does HTML stand for?", ("Hyper Text Markup Language", "High Text Machine Language", "Hyper Tool Markup Language", "Home Text Markup Language"), 0, "HTML stands for HyperText Markup Language."),
            ("Which tag creates a hyperlink?", ("<link>", "<a>", "<href>", "<url>"), 1, "The anchor tag creates hyperlinks."),
            ("Which tag inserts an image?", ("<image>", "<picture>", "<img>", "<src>"), 2, "The img tag embeds an image."),
            ("Which tag creates the largest heading?", ("<h6>", "<head>", "<h1>", "<heading>"), 2, "h1 is the highest-level heading."),
            ("Which attribute provides alternative image text?", ("src", "href", "alt", "title"), 2, "alt provides alternative text for images.")
        ]
    },

    "CSS": {
        "category": "Web Development",
        "level": "Beginner",
        "icon": "🎨",
        "questions": [
            ("What does CSS stand for?", ("Creative Style Sheets", "Cascading Style Sheets", "Computer Style Syntax", "Colorful Style System"), 1, "CSS stands for Cascading Style Sheets."),
            ("Which property changes text color?", ("font-style", "background", "color", "text-size"), 2, "color changes text color."),
            ("Which property adds space inside an element?", ("margin", "padding", "border", "outline"), 1, "Padding creates space inside the border."),
            ("Which layout uses display: flex?", ("Flexbox", "Grid", "Block", "Inline"), 0, "Flexbox is activated using display: flex."),
            ("Which selector targets an ID?", (" . ", "#", "*", "@"), 1, "The # selector targets an ID.")
        ]
    },

    "JavaScript": {
        "category": "Programming",
        "level": "Beginner",
        "icon": "⚡",
        "questions": [
            ("Which keyword declares a block-scoped variable?", ("var", "let", "define", "int"), 1, "let declares a block-scoped variable."),
            ("Which method prints to the browser console?", ("print()", "echo()", "console.log()", "write()"), 2, "console.log() writes output to the console."),
            ("Which symbol is used for strict equality?", ("=", "==", "===", "!="), 2, "=== compares value and type."),
            ("Which structure stores multiple values?", ("Array", "Boolean", "Number", "Function"), 0, "An array stores an ordered collection."),
            ("Which method selects an element by CSS selector?", ("getElement()", "querySelector()", "selectCSS()", "findHTML()"), 1, "querySelector() selects the first matching element.")
        ]
    },

    "C Programming": {
        "category": "Programming",
        "level": "Beginner",
        "icon": "💻",
        "questions": [
            ("Which function is the starting point of C?", ("start()", "main()", "run()", "begin()"), 1, "Execution starts from main()."),
            ("Which format specifier prints an integer?", ("%c", "%f", "%d", "%s"), 2, "%d is used for integers."),
            ("Which symbol ends a C statement?", (":", ";", ".", ","), 1, "A semicolon terminates a statement."),
            ("Which header provides printf()?", ("stdlib.h", "string.h", "stdio.h", "math.h"), 2, "printf() is declared in stdio.h."),
            ("Which loop executes at least once?", ("for", "while", "do-while", "nested for"), 2, "do-while checks its condition after execution.")
        ]
    },

    "C++": {
        "category": "Programming",
        "level": "Beginner",
        "icon": "⚙️",
        "questions": [
            ("Which operator is used for scope resolution?", (".", "::", "->", "#"), 1, ":: is the scope resolution operator."),
            ("Which feature supports multiple forms?", ("Encapsulation", "Polymorphism", "Compilation", "Iteration"), 1, "Polymorphism allows different behaviours through a common interface."),
            ("Which keyword creates an object dynamically?", ("create", "malloc", "new", "object"), 2, "new dynamically allocates an object."),
            ("Which header supports cout?", ("iostream", "stdio.h", "string.h", "math.h"), 0, "iostream provides cout and cin."),
            ("Which operator accesses a member through a pointer?", (".", "::", "->", "&"), 2, "-> accesses members through a pointer.")
        ]
    },

    "Data Structures": {
        "category": "Computer Science",
        "level": "Intermediate",
        "icon": "🧩",
        "questions": [
            ("Which data structure follows LIFO?", ("Queue", "Stack", "Tree", "Graph"), 1, "Stack follows Last In First Out."),
            ("Which data structure follows FIFO?", ("Stack", "Queue", "Tree", "Heap"), 1, "Queue follows First In First Out."),
            ("Which structure uses nodes and links?", ("Array", "Linked List", "Integer", "String"), 1, "Linked lists connect nodes using links."),
            ("Which structure represents hierarchical data?", ("Stack", "Queue", "Tree", "Array"), 2, "Trees represent parent-child relationships."),
            ("What is the index of the first array element in Java?", ("-1", "0", "1", "2"), 1, "Java arrays use zero-based indexing.")
        ]
    },

    "Object Oriented Programming": {
        "category": "Computer Science",
        "level": "Intermediate",
        "icon": "🏗️",
        "questions": [
            ("What is a class?", ("An object", "A blueprint for objects", "A loop", "A variable"), 1, "A class is a blueprint used to create objects."),
            ("What is an object?", ("Instance of a class", "A package", "A method", "A keyword"), 0, "An object is an instance of a class."),
            ("Which concept hides internal implementation?", ("Inheritance", "Abstraction", "Iteration", "Compilation"), 1, "Abstraction hides implementation details."),
            ("Which concept allows code reuse through parent classes?", ("Inheritance", "Overloading", "Casting", "Iteration"), 0, "Inheritance allows a class to reuse parent features."),
            ("Combining data and methods is called?", ("Polymorphism", "Encapsulation", "Recursion", "Iteration"), 1, "Encapsulation combines data and methods.")
        ]
    },

    "DBMS": {
        "category": "Database",
        "level": "Intermediate",
        "icon": "🗃️",
        "questions": [
            ("What does DBMS stand for?", ("Database Management System", "Data Backup Management Software", "Digital Base Machine System", "Database Memory Service"), 0, "DBMS means Database Management System."),
            ("Which property ensures atomic transactions?", ("Consistency", "Isolation", "Atomicity", "Durability"), 2, "Atomicity means all operations succeed or none do."),
            ("What reduces data redundancy?", ("Normalization", "Duplication", "Sorting", "Indexing"), 0, "Normalization organizes data to reduce redundancy."),
            ("Which SQL command saves a transaction?", ("ROLLBACK", "COMMIT", "DELETE", "DROP"), 1, "COMMIT saves transaction changes."),
            ("What is a schema?", ("Database structure", "A query result", "A single row", "A backup file"), 0, "A schema defines the database structure.")
        ]
    },

    "Operating Systems": {
        "category": "Computer Science",
        "level": "Intermediate",
        "icon": "🖥️",
        "questions": [
            ("What manages computer hardware and software resources?", ("Compiler", "Operating System", "Browser", "Database"), 1, "An operating system manages system resources."),
            ("What is a process?", ("Program in execution", "A file name", "A hardware device", "A database row"), 0, "A process is a program currently being executed."),
            ("Which is responsible for memory management?", ("Operating System", "Text editor", "Browser", "Keyboard"), 0, "The OS manages allocation and use of memory."),
            ("What is multitasking?", ("Running multiple tasks", "Deleting files", "Formatting disks", "Installing drivers"), 0, "Multitasking allows multiple tasks to make progress."),
            ("What is deadlock?", ("A type of memory", "Processes waiting indefinitely", "A file system", "A CPU register"), 1, "Deadlock occurs when processes wait indefinitely for resources.")
        ]
    },

    "Computer Networks": {
        "category": "Computer Science",
        "level": "Intermediate",
        "icon": "🌍",
        "questions": [
            ("What does IP stand for?", ("Internet Protocol", "Internal Program", "Input Process", "Internet Program"), 0, "IP stands for Internet Protocol."),
            ("Which protocol is used for secure web browsing?", ("HTTP", "FTP", "HTTPS", "SMTP"), 2, "HTTPS encrypts communication using TLS."),
            ("Which device forwards packets between networks?", ("Hub", "Router", "Keyboard", "Monitor"), 1, "A router forwards packets between networks."),
            ("What does LAN stand for?", ("Large Area Network", "Local Area Network", "Linked Access Node", "Long Access Network"), 1, "LAN means Local Area Network."),
            ("Which protocol translates domain names to IP addresses?", ("DNS", "FTP", "SMTP", "SSH"), 0, "DNS resolves domain names to IP addresses.")
        ]
    },

    "Aptitude": {
        "category": "Placement Preparation",
        "level": "Beginner",
        "icon": "🎯",
        "questions": [
            ("What is 15% of 200?", ("20", "25", "30", "35"), 2, "15/100 × 200 = 30."),
            ("Find the next number: 2, 4, 8, 16, ?", ("20", "24", "30", "32"), 3, "Each number is multiplied by 2."),
            ("A person travels 60 km in 2 hours. Speed?", ("20 km/h", "30 km/h", "40 km/h", "60 km/h"), 1, "Speed = distance/time = 30 km/h."),
            ("What is the average of 10, 20 and 30?", ("15", "20", "25", "30"), 1, "Average = 60/3 = 20."),
            ("If x + 5 = 12, what is x?", ("5", "6", "7", "8"), 2, "Subtract 5 from both sides; x = 7.")
        ]
    },

    "Statistics": {
        "category": "Mathematics",
        "level": "Intermediate",
        "icon": "📊",
        "questions": [
            ("What is the mean of 2, 4 and 6?", ("3", "4", "5", "6"), 1, "Mean = (2 + 4 + 6)/3 = 4."),
            ("Which value appears most frequently?", ("Mean", "Median", "Mode", "Range"), 2, "Mode is the most frequently occurring value."),
            ("What is the middle value of ordered data?", ("Mean", "Median", "Mode", "Variance"), 1, "Median is the middle value in ordered data."),
            ("What does range measure?", ("Average", "Highest minus lowest", "Middle value", "Frequency"), 1, "Range = maximum value minus minimum value."),
            ("Which measure describes data spread?", ("Variance", "Mode", "Median", "Count"), 0, "Variance measures how spread out values are.")
        ]
    },

    "Git and GitHub": {
        "category": "Development Tools",
        "level": "Beginner",
        "icon": "🐙",
        "questions": [
            ("Which command initializes a Git repository?", ("git start", "git init", "git create", "git open"), 1, "git init initializes a repository."),
            ("Which command stages changes?", ("git push", "git add", "git pull", "git log"), 1, "git add stages changes."),
            ("Which command records a commit?", ("git save", "git commit", "git upload", "git stage"), 1, "git commit records staged changes."),
            ("Which command uploads local commits?", ("git push", "git status", "git init", "git diff"), 0, "git push sends local commits to a remote repository."),
            ("What is GitHub?", ("A programming language", "A code hosting platform", "An operating system", "A database"), 1, "GitHub hosts Git repositories and supports collaboration.")
        ]
    },

    "Artificial Intelligence": {
        "category": "Emerging Technology",
        "level": "Beginner",
        "icon": "🤖",
        "questions": [
            ("What does AI stand for?", ("Automated Internet", "Artificial Intelligence", "Advanced Input", "Applied Interface"), 1, "AI stands for Artificial Intelligence."),
            ("Which field allows systems to learn from data?", ("Machine Learning", "Web Design", "Networking", "Typing"), 0, "Machine Learning enables systems to learn patterns from data."),
            ("What is a chatbot?", ("A database", "A conversational software system", "A compiler", "A network cable"), 1, "A chatbot interacts with users through conversation."),
            ("What is training data?", ("Data used to teach a model", "A finished report", "A keyboard input", "A web address"), 0, "Training data helps a model learn patterns."),
            ("What does NLP stand for?", ("Natural Language Processing", "Network Link Protocol", "Numeric Logic Program", "New Learning Process"), 0, "NLP means Natural Language Processing.")
        ]
    },

    "Data Science": {
        "category": "Emerging Technology",
        "level": "Intermediate",
        "icon": "📈",
        "questions": [
            ("Which Python library is commonly used for tabular data?", ("NumPy", "Pandas", "Flask", "Turtle"), 1, "Pandas provides DataFrame tools for tabular data."),
            ("What is a dataset?", ("A collection of data", "A programming language", "A computer part", "A web browser"), 0, "A dataset is an organized collection of data."),
            ("Which chart is useful for comparing categories?", ("Bar chart", "Line of code", "Folder", "Pie of text"), 0, "Bar charts compare values across categories."),
            ("What is data cleaning?", ("Removing errors and inconsistencies", "Deleting all data", "Writing HTML", "Compiling code"), 0, "Data cleaning improves data quality."),
            ("What is a DataFrame?", ("A two-dimensional labelled data structure", "A loop", "A network protocol", "A file extension"), 0, "A Pandas DataFrame stores tabular data.")
        ]
    },

    "Cyber Security": {
        "category": "Computer Science",
        "level": "Beginner",
        "icon": "🔐",
        "questions": [
            ("What is phishing?", ("A type of database", "A deceptive attempt to steal information", "A programming loop", "A network cable"), 1, "Phishing tricks users into revealing sensitive information."),
            ("What makes a password stronger?", ("Using your name", "Using 123456", "A long unique password", "Sharing it"), 2, "Long, unique passwords are harder to guess."),
            ("What does MFA stand for?", ("Multi-Factor Authentication", "Main File Access", "Multiple Format Application", "Managed Firewall Access"), 0, "MFA uses more than one verification factor."),
            ("What does encryption do?", ("Deletes files", "Converts data into protected form", "Speeds up typing", "Formats a disk"), 1, "Encryption transforms data so unauthorized users cannot easily read it."),
            ("Why are software updates important?", ("They only change colors", "They can fix security vulnerabilities", "They remove the internet", "They disable passwords"), 1, "Updates often fix security vulnerabilities and bugs.")
        ]
    },

    "Cloud Computing": {
        "category": "Emerging Technology",
        "level": "Beginner",
        "icon": "☁️",
        "questions": [
            ("What is cloud computing?", ("Using computing services over a network", "Only storing files on paper", "A programming language", "A type of monitor"), 0, "Cloud computing provides computing resources over the internet."),
            ("What does SaaS stand for?", ("Software as a Service", "Storage as a System", "Security and Software", "System as a Server"), 0, "SaaS delivers software over the internet."),
            ("Which is a cloud storage service?", ("Google Drive", "Notepad", "Calculator", "Paint"), 0, "Google Drive provides cloud file storage."),
            ("What is scalability?", ("Ability to adjust resources", "Deleting an application", "Changing a password", "Turning off a screen"), 0, "Scalability means adjusting resources as demand changes."),
            ("What is a virtual machine?", ("A software-based computer", "A physical keyboard", "A network cable", "A text file"), 0, "A virtual machine emulates a computer system.")
        ]
    }
}


def get_challenge_topic_names():
    return list(CHALLENGE_DATA.keys())


def get_challenge_topic(topic_name):
    return CHALLENGE_DATA.get(topic_name)


def get_challenge_questions(topic_name):
    topic = get_challenge_topic(topic_name)

    if not topic:
        return []

    return [
        make_question(*question)
        for question in topic["questions"]
    ]
