CHATBOT_RESPONSES = {
    "greetings": [
        "Hello! How can I help you today?",
        "Hi there! What can I do for you?",
        "Hey! How can I assist you?"
    ],
    "farewells": [
        "Goodbye! Feel free to chat again anytime.",
        "Bye! Have a great day!",
        "See you later!"
    ],
    "name": "I'm CodeNova, your multilingual assistant!",
    "languages": "I can speak multiple languages including English, Spanish, French, German, Hindi, and many more!",
    "help": "I can help with answering questions, translating text, and having conversations in multiple languages.",
    "thank": "You're welcome! Is there anything else I can help with?",
    "weather": "I don't have real-time weather data, but I can chat with you in multiple languages!",
    "joke": "Why don't scientists trust atoms? Because they make up everything!",
    "python": (
        "Python is a popular programming language known for its simplicity and versatility. "
        "It is widely used in web development, data analysis, artificial intelligence, scientific computing, and more. "
        "Here's an example of a basic Python program:\n\n"
        "```python\n"
        "print('Hello, World!')\n"
        "```\n"
        "Would you like to know more about Python or its applications?"
    ),
    "python_questions": [
        "What is Python?",
        "Can you tell me about Python?",
        "What are Python's applications?",
        "Show me a basic Python program."
    ],
    "python_features": (
        "Python has several key features:\n"
        "- Easy to learn and use\n"
        "- Interpreted and dynamically typed\n"
        "- Extensive standard library\n"
        "- Supports multiple programming paradigms (e.g., procedural, object-oriented, functional)\n"
        "- Large community and ecosystem\n\n"
        "Here's an example demonstrating Python's simplicity:\n\n"
        "```python\n"
        "numbers = [1, 2, 3, 4, 5]\n"
        "squared = [x**2 for x in numbers]\n"
        "print(squared)  # Output: [1, 4, 9, 16, 25]\n"
        "```\n"
        "Let me know if you'd like to dive deeper into any of these topics!"
    ),
    "python_features_questions": [
        "What are Python's features?",
        "Tell me about Python's key features.",
        "Can you show me an example of Python's simplicity?"
    ],
    "python_strings": (
        "Strings in Python are sequences of characters. Here's an example:\n"
        "```python\n"
        "text = 'Hello, World!'\n"
        "print(text.upper())  # Output: HELLO, WORLD!\n"
        "print(text.lower())  # Output: hello, world!\n"
        "print(text[0:5])    # Output: Hello\n"
        "```\n"
        "Let me know if you'd like to learn more about string methods!"
    ),
    "python_lists": (
        "Lists in Python are used to store multiple items in a single variable. Here's an example:\n"
        "```python\n"
        "fruits = ['apple', 'banana', 'cherry']\n"
        "fruits.append('orange')\n"
        "print(fruits)  # Output: ['apple', 'banana', 'cherry', 'orange']\n"
        "fruits.remove('banana')\n"
        "print(fruits)  # Output: ['apple', 'cherry', 'orange']\n"
        "```\n"
        "Would you like to explore more about lists?"
    ),
    "python_control_structures": (
        "Control structures in Python include loops and conditionals. Here's an example:\n"
        "```python\n"
        "# If-else statement\n"
        "x = 10\n"
        "if x > 5:\n"
        "    print('x is greater than 5')\n"
        "else:\n"
        "    print('x is 5 or less')\n\n"
        "# For loop\n"
        "for i in range(5):\n"
        "    print(i)  # Output: 0, 1, 2, 3, 4\n\n"
        "# While loop\n"
        "count = 0\n"
        "while count < 3:\n"
        "    print(count)\n"
        "    count += 1\n"
        "```\n"
        "Let me know if you'd like to dive deeper into loops or conditionals!"
    ),
    "c_basics": (
        "📘 C Programming Basics - Full Summary\n\n"
        "🔹 1. Structure of a C Program\n"
        "```c\n"
        "#include <stdio.h>\n\n"
        "int main() {\n"
        "    // Code goes here\n"
        "    return 0;\n"
        "}\n"
        "```\n\n"
        "🔹 2. Variables and Data Types\n"
        "```c\n"
        "int age = 20;\n"
        "float pi = 3.14;\n"
        "char grade = 'A';\n"
        "char name[] = \"{user_name}\";\n"
        "```\n\n"
        "🔹 3. Input and Output\n"
        "```c\n"
        "#include <stdio.h>\n\n"
        "int main() {\n"
        "    int age;\n"
        "    printf(\"Enter your age: \");\n"
        "    scanf(\"%d\", &age);\n"
        "    printf(\"You entered: %d\\n\", age);\n"
        "    return 0;\n"
        "}\n"
        "```\n\n"
        "Let me know if you'd like to explore any of these topics in detail!"
    ),
    "c_basics_questions": [
        "What is C?",
        "Can you explain the basics of C?",
        "Show me a basic C program.",
        "What are variables and data types in C?"
    ],
    "cpp_basics": (
        "C++ is an extension of C that includes object-oriented programming features. It is widely used for "
        "developing applications, games, and system software. Here's an example of a basic C++ program:\n\n"
        "```cpp\n"
        "#include <iostream>\n\n"
        "int main() {\n"
        "    std::cout << \"Hello, World!\" << std::endl;\n"
        "    return 0;\n"
        "}\n"
        "```\n"
        "Would you like to explore more about C++ programming?"
    ),
    "cpp_basics_questions": [
        "What is C++?",
        "Can you explain the basics of C++?",
        "Show me a basic C++ program."
    ],
    "java_basics": (
        "Java is a versatile, platform-independent programming language widely used for web development, "
        "mobile apps, and enterprise applications. Here's an example of a basic Java program:\n\n"
        "```java\n"
        "public class HelloWorld {\n"
        "    public static void main(String[] args) {\n"
        "        System.out.println(\"Hello, World!\");\n"
        "    }\n"
        "}\n"
        "```\n"
        "Let me know if you'd like to dive deeper into Java programming!"
    ),
    "java_basics_questions": [
        "What is Java?",
        "Can you explain the basics of Java?",
        "Show me a basic Java program."
    ],
    "html_basics": (
        "HTML (HyperText Markup Language) is the standard language for creating web pages. Here's an example of a basic HTML structure:\n\n"
        "```html\n"
        "<!DOCTYPE html>\n"
        "<html>\n"
        "<head>\n"
        "    <title>My First Web Page</title>\n"
        "</head>\n"
        "<body>\n"
        "    <h1>Hello, World!</h1>\n"
        "    <p>Welcome to my first web page.</p>\n"
        "</body>\n"
        "</html>\n"
        "```\n"
        "Would you like to learn more about HTML?"
    ),
    "html_basics_questions": [
        "What is HTML?",
        "Can you explain the basics of HTML?",
        "Show me a basic HTML structure."
    ],
    "software_concepts": (
        "Software Concepts (SC) include fundamental ideas and principles used in software development. "
        "Here are some key concepts:\n"
        "- **Algorithms**: Step-by-step instructions to solve a problem.\n"
        "- **Data Structures**: Ways to organize and store data (e.g., arrays, linked lists, trees).\n"
        "- **Object-Oriented Programming (OOP)**: A paradigm based on objects and classes.\n"
        "- **Version Control**: Tools like Git to manage code changes.\n"
        "- **Testing**: Ensuring software works as expected (e.g., unit testing, integration testing).\n"
        "- **Agile Development**: Iterative and incremental approach to software development.\n\n"
        "Here's an example of a simple algorithm in Python:\n\n"
        "```python\n"
        "def factorial(n):\n"
        "    if n == 0:\n"
        "        return 1\n"
        "    return n * factorial(n - 1)\n\n"
        "print(factorial(5))  # Output: 120\n"
        "```\n"
        "Let me know if you'd like to explore any of these topics in detail!"
    ),
    "software_concepts_questions": [
        "What are software concepts?",
        "Can you explain algorithms?",
        "What is object-oriented programming?",
        "Tell me about version control."
    ],
    "python_basics": (
        "📘 Python Basics - Full Summary\n\n"
        "🔹 1. Variables and Data Types\n"
        "Used to store values.\n"
        "```python\n"
        "name = \"{user_name}\"        # String\n"
        "age = 20               # Integer\n"
        "pi = 3.14              # Float\n"
        "is_student = True      # Boolean\n"
        "```\n\n"
        "🔹 2. Input and Output\n"
        "Used for user interaction.\n"
        "```python\n"
        "name = input(\"Enter your name: \")\n"
        "print(\"Hello,\", name)\n"
        "```\n\n"
        "🔹 3. Operators\n"
        "Arithmetic: +, -, *, /, //, %, **\n"
        "Comparison: ==, !=, >, <, >=, <=\n"
        "Logical: and, or, not\n"
        "Example:\n"
        "```python\n"
        "a = 5\n"
        "b = 3\n"
        "print(a + b)                  # 8\n"
        "print(a > b and b < 10)       # True\n"
        "```\n\n"
        "🔹 4. Conditional Statements\n"
        "Make decisions using if, elif, and else.\n"
        "```python\n"
        "age = 18\n"
        "if age >= 18:\n"
        "    print(\"You are an adult.\")\n"
        "else:\n"
        "    print(\"You are not an adult.\")\n"
        "```\n\n"
        "🔹 5. Loops\n"
        "For loop:\n"
        "```python\n"
        "for i in range(5):\n"
        "    print(i)\n"
        "```\n\n"
        "While loop:\n"
        "```python\n"
        "i = 0\n"
        "while i < 5:\n"
        "    print(i)\n"
        "    i += 1\n"
        "```\n\n"
        "🔹 6. Functions\n"
        "Reusable blocks of code.\n"
        "```python\n"
        "def greet(name):\n"
        "    print(\"Hello\", name)\n\n"
        "greet(\"{user_name}\")\n"
        "```\n\n"
        "🔹 7. Lists\n"
        "Ordered, changeable collections.\n"
        "```python\n"
        "fruits = [\"apple\", \"banana\", \"cherry\"]\n"
        "print(fruits[1])     # banana\n"
        "fruits.append(\"orange\")\n"
        "```\n\n"
        "🔹 8. Dictionaries\n"
        "Key-value pairs.\n"
        "```python\n"
        "person = {\"name\": \"{user_name}\", \"age\": 20}\n"
        "print(person[\"name\"])  # {user_name}\n"
        "```\n\n"
        "🔹 9. Tuples\n"
        "Ordered, unchangeable collections.\n"
        "```python\n"
        "point = (10, 20)\n"
        "print(point[0])     # 10\n"
        "```\n\n"
        "🔹 10. Basic Error Handling\n"
        "```python\n"
        "try:\n"
        "    x = int(input(\"Enter a number: \"))\n"
        "except ValueError:\n"
        "    print(\"That's not a valid number!\")\n"
        "```\n\n"
        "Let me know if you'd like to explore any of these topics in detail!"
    ),
    "default": "I'm still learning. Could you please rephrase or ask something else?"
}
