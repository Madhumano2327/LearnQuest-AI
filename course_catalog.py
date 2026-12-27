
COURSES = {
    "python": {
        "name": "Python Programming",
        "category": "Programming",
        "icon": "code",
        "description": "Learn Python from beginner to advanced with practical coding.",
        "level": "Beginner to Advanced",
        "modules": [
            ("Python Fundamentals", [
                "Introduction to Python", "Installation and Setup",
                "Syntax and Indentation", "Variables and Data Types",
                "Input and Output", "Type Casting", "Operators"
            ]),
            ("Programming Logic", [
                "If Else Conditions", "Nested Conditions", "For Loop",
                "While Loop", "Break and Continue", "Nested Loops",
                "Patterns and Number Programs"
            ]),
            ("Functions and Collections", [
                "Functions", "Arguments and Return", "Lambda Functions",
                "Recursion", "Strings", "Lists", "Tuples", "Sets",
                "Dictionaries", "Comprehensions"
            ]),
            ("Advanced Python", [
                "OOP", "Classes and Objects", "Inheritance",
                "Polymorphism", "Encapsulation", "Abstraction",
                "Exception Handling", "File Handling", "Modules",
                "Decorators", "Generators", "Iterators"
            ]),
            ("Professional Python", [
                "APIs", "JSON", "SQLite", "MySQL",
                "Automation", "Web Scraping", "Testing",
                "Debugging", "Multithreading", "Async Python"
            ])
        ],
        "projects": [
            "Calculator", "Student Management System",
            "Expense Tracker", "Library Management System",
            "Weather Application", "Automation Tool"
        ]
    },

    "java": {
        "name": "Java Programming",
        "category": "Programming",
        "icon": "coffee",
        "description": "Master Java programming and object-oriented development.",
        "level": "Beginner to Advanced",
        "modules": [
            ("Java Basics", [
                "Introduction to Java", "JDK and JVM",
                "Installation and Setup", "First Java Program",
                "Variables", "Data Types", "Type Casting",
                "Operators", "Input and Output"
            ]),
            ("Control Flow", [
                "If Else", "Switch", "For Loop", "While Loop",
                "Do While", "Break and Continue", "Nested Loops",
                "Pattern Programs"
            ]),
            ("Methods and Arrays", [
                "Methods", "Method Overloading", "Recursion",
                "One Dimensional Arrays", "Two Dimensional Arrays",
                "Strings", "StringBuilder"
            ]),
            ("Object Oriented Java", [
                "Classes and Objects", "Constructors",
                "This Keyword", "Inheritance", "Polymorphism",
                "Encapsulation", "Abstraction", "Interfaces",
                "Method Overriding", "Packages"
            ]),
            ("Advanced Java", [
                "Exception Handling", "Collections Framework",
                "ArrayList", "LinkedList", "HashMap", "HashSet",
                "Generics", "File Handling", "Multithreading",
                "JDBC", "Streams and Lambda"
            ])
        ],
        "projects": [
            "Banking Application", "Student Management System",
            "Library Management System", "Employee Payroll System"
        ]
    },

    "dsa": {
        "name": "Data Structures and Algorithms",
        "category": "Computer Science",
        "icon": "network",
        "description": "Master problem solving, algorithms and coding interviews.",
        "level": "Beginner to Advanced",
        "modules": [
            ("DSA Foundations", [
                "Introduction to DSA", "Time Complexity",
                "Space Complexity", "Big O Notation",
                "Best Average Worst Case", "Recursion"
            ]),
            ("Linear Data Structures", [
                "Arrays", "Array Operations", "Strings",
                "Linked Lists", "Singly Linked List",
                "Doubly Linked List", "Circular Linked List",
                "Stacks", "Queues", "Circular Queue", "Deque"
            ]),
            ("Searching and Sorting", [
                "Linear Search", "Binary Search",
                "Bubble Sort", "Selection Sort", "Insertion Sort",
                "Merge Sort", "Quick Sort", "Counting Sort"
            ]),
            ("Non Linear Data Structures", [
                "Trees", "Binary Trees", "Binary Search Trees",
                "Tree Traversals", "Heaps", "Priority Queue",
                "Graphs", "Graph Representation", "BFS", "DFS"
            ]),
            ("Advanced Algorithms", [
                "Hashing", "Two Pointer Technique",
                "Sliding Window", "Greedy Algorithms",
                "Backtracking", "Dynamic Programming",
                "Shortest Path Algorithms", "Disjoint Set Union",
                "Trie", "Bit Manipulation"
            ])
        ],
        "projects": [
            "Browser History using Stack",
            "Task Scheduler using Queue",
            "Contact Search using Hashing",
            "Route Finder using Graphs"
        ]
    },

    "c": {
        "name": "C Programming",
        "category": "Programming",
        "icon": "terminal",
        "description": "Learn programming fundamentals using C.",
        "level": "Beginner to Advanced",
        "modules": [
            ("C Fundamentals", [
                "Introduction to C", "Compiler and Setup",
                "First C Program", "Variables", "Data Types",
                "Input Output", "Operators"
            ]),
            ("Control Structures", [
                "If Else", "Switch", "Loops", "Nested Loops",
                "Break", "Continue", "Pattern Programs"
            ]),
            ("Functions and Arrays", [
                "Functions", "Recursion", "Arrays",
                "Two Dimensional Arrays", "Strings"
            ]),
            ("Pointers and Memory", [
                "Pointers", "Pointer Arithmetic",
                "Pointers and Arrays", "Dynamic Memory Allocation",
                "malloc", "calloc", "realloc", "free"
            ]),
            ("Advanced C", [
                "Structures", "Unions", "Enums",
                "File Handling", "Preprocessor",
                "Storage Classes", "Data Structures in C"
            ])
        ],
        "projects": [
            "Calculator", "Student Record System",
            "Banking System", "Inventory Management"
        ]
    },

    "cpp": {
        "name": "C++ Programming",
        "category": "Programming",
        "icon": "code",
        "description": "Learn C++, OOP and competitive programming.",
        "level": "Beginner to Advanced",
        "modules": [
            ("C++ Fundamentals", [
                "Introduction to C++", "Setup and Compiler",
                "Variables", "Data Types", "Input Output",
                "Operators", "Conditions", "Loops"
            ]),
            ("Functions and Arrays", [
                "Functions", "Function Overloading",
                "Recursion", "Arrays", "Strings",
                "Pointers", "References"
            ]),
            ("Object Oriented Programming", [
                "Classes", "Objects", "Constructors",
                "Destructors", "Inheritance", "Polymorphism",
                "Encapsulation", "Abstraction"
            ]),
            ("STL", [
                "Vectors", "Pairs", "Stacks", "Queues",
                "Sets", "Maps", "Iterators", "Algorithms"
            ]),
            ("Advanced C++", [
                "Templates", "Exception Handling",
                "File Handling", "Smart Pointers",
                "Lambda Expressions", "Competitive Programming"
            ])
        ],
        "projects": [
            "Banking System", "Inventory System",
            "Student Database", "Console Game"
        ]
    },

    "html": {
        "name": "HTML",
        "category": "Web Development",
        "icon": "globe",
        "description": "Build the structure of professional websites.",
        "level": "Beginner to Advanced",
        "modules": [
            ("HTML Fundamentals", [
                "Introduction to HTML", "HTML Document Structure",
                "Headings and Paragraphs", "Text Formatting",
                "Links", "Images", "Lists"
            ]),
            ("HTML Forms", [
                "Forms", "Input Types", "Labels",
                "Radio Buttons", "Checkboxes", "Select",
                "Textarea", "Form Validation"
            ]),
            ("Semantic HTML", [
                "Header", "Navigation", "Main",
                "Section", "Article", "Aside", "Footer"
            ]),
            ("Advanced HTML", [
                "Tables", "Audio and Video", "iFrames",
                "HTML Entities", "Meta Tags",
                "Accessibility", "SEO Basics",
                "Data Attributes", "Canvas Introduction"
            ])
        ],
        "projects": [
            "Personal Portfolio", "Registration Form",
            "Restaurant Website", "Product Landing Page"
        ]
    },

    "css": {
        "name": "CSS",
        "category": "Web Development",
        "icon": "palette",
        "description": "Create beautiful responsive website designs.",
        "level": "Beginner to Advanced",
        "modules": [
            ("CSS Fundamentals", [
                "Introduction to CSS", "Inline Internal External CSS",
                "Selectors", "Colors", "Backgrounds",
                "Fonts", "Text Styling", "Units"
            ]),
            ("Layout Fundamentals", [
                "Box Model", "Margin and Padding",
                "Display", "Position", "Z Index",
                "Overflow", "Float"
            ]),
            ("Modern Layout", [
                "Flexbox", "CSS Grid", "Alignment",
                "Responsive Design", "Media Queries",
                "Mobile First Design"
            ]),
            ("Advanced CSS", [
                "Pseudo Classes", "Pseudo Elements",
                "Transitions", "Transforms", "Animations",
                "CSS Variables", "Gradients",
                "Shadows", "Custom Properties"
            ])
        ],
        "projects": [
            "Responsive Portfolio", "Pricing Cards",
            "Dashboard UI", "Animated Landing Page"
        ]
    },

    "javascript": {
        "name": "JavaScript",
        "category": "Web Development",
        "icon": "code",
        "description": "Make websites interactive and dynamic.",
        "level": "Beginner to Advanced",
        "modules": [
            ("JavaScript Fundamentals", [
                "Introduction to JavaScript", "Variables",
                "Data Types", "Operators", "Type Conversion",
                "Conditions", "Loops"
            ]),
            ("Core JavaScript", [
                "Functions", "Arrow Functions", "Arrays",
                "Array Methods", "Objects", "Strings",
                "Destructuring", "Spread and Rest"
            ]),
            ("DOM and Events", [
                "DOM Introduction", "Selecting Elements",
                "Changing HTML and CSS", "Event Listeners",
                "Form Validation", "Event Bubbling"
            ]),
            ("Advanced JavaScript", [
                "Scope", "Hoisting", "Closures",
                "Callbacks", "Promises", "Async Await",
                "Fetch API", "Error Handling",
                "Local Storage", "ES Modules"
            ])
        ],
        "projects": [
            "To Do Application", "Weather App",
            "Quiz Application", "Expense Tracker"
        ]
    },

    "react": {
        "name": "React.js",
        "category": "Web Development",
        "icon": "atom",
        "description": "Build modern frontend applications.",
        "level": "Intermediate to Advanced",
        "modules": [
            ("React Fundamentals", [
                "Introduction to React", "Project Setup",
                "JSX", "Components", "Props",
                "State", "Event Handling"
            ]),
            ("React Hooks", [
                "useState", "useEffect", "useRef",
                "useContext", "Custom Hooks"
            ]),
            ("Application Development", [
                "Conditional Rendering", "Lists and Keys",
                "Forms", "Form Validation",
                "React Router", "API Integration"
            ]),
            ("Advanced React", [
                "Context API", "State Management",
                "Performance Optimization", "Lazy Loading",
                "Error Boundaries", "Testing",
                "Deployment"
            ])
        ],
        "projects": [
            "Task Manager", "E-commerce Frontend",
            "Learning Dashboard", "Weather Dashboard"
        ]
    },

    "sql": {
        "name": "SQL and MySQL",
        "category": "Database",
        "icon": "database",
        "description": "Learn database design and query writing.",
        "level": "Beginner to Advanced",
        "modules": [
            ("SQL Fundamentals", [
                "Introduction to Databases", "RDBMS",
                "Database Creation", "Tables",
                "Data Types", "Primary Key", "Foreign Key"
            ]),
            ("SQL Queries", [
                "SELECT", "WHERE", "ORDER BY",
                "DISTINCT", "LIMIT", "LIKE",
                "BETWEEN", "IN", "Aggregate Functions"
            ]),
            ("Database Operations", [
                "INSERT", "UPDATE", "DELETE",
                "ALTER", "DROP", "TRUNCATE",
                "Constraints", "Default Values"
            ]),
            ("Advanced SQL", [
                "GROUP BY", "HAVING", "Joins",
                "Inner Join", "Left Join", "Right Join",
                "Subqueries", "Views", "Indexes",
                "Stored Procedures", "Transactions"
            ])
        ],
        "projects": [
            "Student Database", "Hospital Database",
            "E-commerce Database", "Banking Database"
        ]
    },

    "dbms": {
        "name": "Database Management Systems",
        "category": "Computer Science",
        "icon": "database",
        "description": "Understand how databases store and manage information.",
        "level": "Beginner to Advanced",
        "modules": [
            ("DBMS Fundamentals", [
                "Introduction to DBMS", "File System vs DBMS",
                "Database Architecture", "Data Models",
                "Schema and Instance"
            ]),
            ("Database Design", [
                "ER Model", "Entities and Attributes",
                "Relationships", "ER Diagrams",
                "Keys", "Functional Dependencies"
            ]),
            ("Normalization", [
                "Normalization", "1NF", "2NF", "3NF",
                "BCNF", "Denormalization"
            ]),
            ("Advanced DBMS", [
                "Transactions", "ACID Properties",
                "Concurrency Control", "Deadlocks",
                "Indexing", "Query Processing",
                "Database Recovery", "NoSQL Introduction"
            ])
        ],
        "projects": [
            "Hospital Database Design",
            "College Management Database",
            "Online Shopping Database"
        ]
    },

    "ai_ml": {
        "name": "Artificial Intelligence and Machine Learning",
        "category": "Artificial Intelligence",
        "icon": "brain",
        "description": "Understand AI and build intelligent applications.",
        "level": "Beginner to Advanced",
        "modules": [
            ("AI Foundations", [
                "Introduction to AI", "History of AI",
                "Types of AI", "Intelligent Agents",
                "AI Applications", "Python for AI"
            ]),
            ("Machine Learning", [
                "Introduction to ML", "Supervised Learning",
                "Unsupervised Learning", "Reinforcement Learning",
                "Linear Regression", "Logistic Regression",
                "Decision Trees", "Random Forest",
                "K Nearest Neighbors", "Clustering"
            ]),
            ("ML Development", [
                "Data Preparation", "Feature Engineering",
                "Train Test Split", "Model Training",
                "Model Evaluation", "Overfitting",
                "Underfitting", "Cross Validation"
            ]),
            ("Deep Learning and Generative AI", [
                "Neural Networks", "Deep Learning",
                "CNN", "RNN", "NLP",
                "Transformers", "LLM Fundamentals",
                "Prompt Engineering", "Generative AI",
                "AI Application Development"
            ])
        ],
        "projects": [
            "House Price Prediction",
            "Spam Detection", "Movie Recommendation",
            "Sentiment Analysis", "AI Chatbot"
        ]
    },

    "data_science": {
        "name": "Data Science",
        "category": "Data and Analytics",
        "icon": "chart",
        "description": "Analyze data and discover useful insights.",
        "level": "Beginner to Advanced",
        "modules": [
            ("Data Science Foundations", [
                "Introduction to Data Science",
                "Data Science Lifecycle", "Python Basics",
                "Statistics Fundamentals", "Probability"
            ]),
            ("Data Handling", [
                "NumPy", "Arrays", "Pandas",
                "Series", "DataFrames", "Data Cleaning",
                "Missing Values", "Data Transformation"
            ]),
            ("Data Visualization", [
                "Matplotlib", "Seaborn",
                "Charts and Graphs", "Exploratory Data Analysis",
                "Data Storytelling"
            ]),
            ("Applied Data Science", [
                "Feature Engineering", "Statistics for ML",
                "Scikit-learn", "Regression",
                "Classification", "Clustering",
                "Model Evaluation", "Project Deployment"
            ])
        ],
        "projects": [
            "Sales Analysis", "Customer Segmentation",
            "Student Performance Analysis",
            "Retail Data Dashboard"
        ]
    },

    "git": {
        "name": "Git and GitHub",
        "category": "Developer Tools",
        "icon": "git-branch",
        "description": "Learn version control and team collaboration.",
        "level": "Beginner to Advanced",
        "modules": [
            ("Git Basics", [
                "Introduction to Version Control",
                "Installing Git", "Git Configuration",
                "Repositories", "Working Directory",
                "Staging Area", "Commits"
            ]),
            ("Git Commands", [
                "git init", "git status", "git add",
                "git commit", "git log", "git diff",
                "git reset", "git restore"
            ]),
            ("GitHub Workflow", [
                "GitHub Account", "Creating Repositories",
                "Push", "Pull", "Clone",
                "Branches", "Merge", "Pull Requests"
            ]),
            ("Team Collaboration", [
                "Merge Conflicts", "Forking",
                "Issues", "Code Review",
                "README Files", "GitHub Projects"
            ])
        ],
        "projects": [
            "Publish a Portfolio",
            "Collaborative Project",
            "Manage a Team Repository"
        ]
    },

    "os": {
        "name": "Operating Systems",
        "category": "Computer Science",
        "icon": "monitor",
        "description": "Understand how operating systems work internally.",
        "level": "Beginner to Advanced",
        "modules": [
            ("OS Fundamentals", [
                "Introduction to OS", "Types of OS",
                "OS Architecture", "System Calls",
                "Kernel and Shell"
            ]),
            ("Process Management", [
                "Processes", "Process States",
                "Process Scheduling", "Threads",
                "Context Switching", "IPC"
            ]),
            ("Memory Management", [
                "Memory Allocation", "Paging",
                "Segmentation", "Virtual Memory",
                "Page Replacement", "Thrashing"
            ]),
            ("Advanced OS", [
                "Deadlocks", "Synchronization",
                "Semaphores", "Mutex",
                "File Systems", "Disk Scheduling",
                "Protection and Security"
            ])
        ],
        "projects": [
            "CPU Scheduling Simulator",
            "Memory Allocation Simulator",
            "Banker's Algorithm Simulator"
        ]
    },

    "computer_networks": {
        "name": "Computer Networks",
        "category": "Computer Science",
        "icon": "network",
        "description": "Understand networking and internet communication.",
        "level": "Beginner to Advanced",
        "modules": [
            ("Network Fundamentals", [
                "Introduction to Networks", "Network Types",
                "Network Topologies", "Network Devices",
                "Transmission Media"
            ]),
            ("Network Models", [
                "OSI Model", "TCP/IP Model",
                "Encapsulation", "Network Protocols"
            ]),
            ("Addressing and Routing", [
                "IP Addressing", "IPv4", "IPv6",
                "Subnetting", "MAC Address",
                "DNS", "DHCP", "Routing"
            ]),
            ("Network Security", [
                "TCP and UDP", "HTTP and HTTPS",
                "Firewalls", "Encryption",
                "VPN", "Network Security Basics"
            ])
        ],
        "projects": [
            "Simple Client Server Application",
            "Network Packet Analyzer",
            "Subnet Calculator"
        ]
    },

    "mathematics": {
        "name": "Mathematics",
        "category": "Foundation",
        "icon": "calculator",
        "description": "Build mathematical skills for academics and technology.",
        "level": "Beginner to Advanced",
        "modules": [
            ("Basic Mathematics", [
                "Number Systems", "Fractions",
                "Decimals", "Percentages",
                "Ratio and Proportion", "Averages"
            ]),
            ("Algebra", [
                "Algebraic Expressions", "Linear Equations",
                "Quadratic Equations", "Polynomials",
                "Exponents", "Logarithms"
            ]),
            ("Discrete Mathematics", [
                "Sets", "Relations", "Functions",
                "Logic", "Propositions",
                "Truth Tables", "Combinatorics",
                "Permutations", "Combinations",
                "Graph Theory"
            ]),
            ("Higher Mathematics", [
                "Matrices", "Determinants",
                "Differentiation", "Integration",
                "Probability", "Statistics",
                "Vectors"
            ])
        ],
        "projects": [
            "Scientific Calculator",
            "Probability Simulator",
            "Statistical Data Analyzer"
        ]
    },

    "science": {
        "name": "General Science",
        "category": "Foundation",
        "icon": "flask",
        "description": "Explore scientific concepts through practical examples.",
        "level": "Beginner to Advanced",
        "modules": [
            ("Physics", [
                "Units and Measurements", "Motion",
                "Force", "Work and Energy",
                "Electricity", "Magnetism",
                "Waves", "Light"
            ]),
            ("Chemistry", [
                "Matter", "Atoms and Molecules",
                "Periodic Table", "Chemical Bonding",
                "Acids and Bases", "Chemical Reactions"
            ]),
            ("Biology", [
                "Cell Structure", "Human Body",
                "Genetics", "Evolution",
                "Microorganisms", "Ecosystems"
            ]),
            ("Applied Science", [
                "Scientific Method", "Environmental Science",
                "Renewable Energy", "Space Science",
                "Everyday Science"
            ])
        ],
        "projects": [
            "Solar Energy Model",
            "Water Quality Study",
            "Simple Physics Experiments"
        ]
    }
}


def get_all_courses():
    return COURSES


def get_course(course_id):
    return COURSES.get(course_id)


def get_course_categories():
    return sorted(set(
        course["category"] for course in COURSES.values()
    ))


def get_courses_by_category(category):
    return {
        course_id: course
        for course_id, course in COURSES.items()
        if course["category"] == category
    }


def get_course_count():
    return len(COURSES)


def get_module_count(course):
    return sum(len(module[1]) for module in course["modules"])


def get_all_lessons(course_id):
    course = get_course(course_id)
    if not course:
        return []

    lessons = []
    for module_index, (module_name, topics) in enumerate(course["modules"]):
        for topic_index, topic in enumerate(topics):
            lessons.append({
                "module_index": module_index,
                "topic_index": topic_index,
                "module": module_name,
                "title": topic
            })

    return lessons
