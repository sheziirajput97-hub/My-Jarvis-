
import datetime
import webbrowser
import ast
import operator
import urllib.request
import xml.etree.ElementTree as ET

# =====================================
#          MY JARVIS AI
#             VERSION 2.0
# =====================================

print("=" * 40)
print("       WELCOME TO MY JARVIS")
print("       ADVANCED AI ASSISTANT")
print("=" * 40)

name = input("\nWhat is your name? ")

print(f"\nHello {name}! I am Jarvis.")
print("Your personal assistant is ready!")
print("Type 'help' to see my commands.")


def calculate(expression):
    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    def solve(node):
        if isinstance(node, ast.Expression):
            return solve(node.body)

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value

        if isinstance(node, ast.BinOp):
            op = type(node.op)
            if op in operations:
                return operations[op](
                    solve(node.left),
                    solve(node.right)
                )

        raise ValueError("Invalid calculation")

    return solve(ast.parse(expression, mode="eval"))


def get_news():

    print("\nJarvis: Connecting to world news...")

    url = "https://feeds.bbci.co.uk/news/world/rss.xml"

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        response = urllib.request.urlopen(
            request, timeout=15
        )

        data = response.read()
        root = ET.fromstring(data)

        items = root.findall(".//item")

        print("\n===== LATEST WORLD NEWS =====\n")

        if not items:
            print("Jarvis: No news available.")
            return

        for number, item in enumerate(items[:10], 1):

            title = item.findtext("title", "No title")
            link = item.findtext("link", "")

            print(f"{number}. {title}")
            print("Link:", link)
            print("-" * 35)

        print("\nJarvis: News update completed!")

    except Exception as error:
        print("\nJarvis: Internet or news connection failed.")
        print("Details:", error)


def jarvis():

    while True:

        command = input("\nYou: ").lower().strip()

        if command in ["hello", "hi", "hey"]:
            print("Jarvis: Hello! How can I help you?")

        elif "your name" in command:
            print("Jarvis: My name is Jarvis.")

        elif "time" in command:
            now = datetime.datetime.now()
            print("Jarvis:", now.strftime("%I:%M %p"))

        elif "date" in command:
            today = datetime.date.today()
            print("Jarvis:", today.strftime("%d %B %Y"))

        elif "news" in command:
            get_news()

        elif "google" in command:
            webbrowser.open("https://www.google.com")

        elif "youtube" in command:
            webbrowser.open("https://www.youtube.com")

        elif command.startswith("search "):
            query = command[7:]
            webbrowser.open(
                "https://www.google.com/search?q="
                + urllib.parse.quote_plus(query)
            )

        elif command.startswith("calculate "):
            try:
                answer = calculate(command[10:])
                print("Jarvis: Answer =", answer)
            except Exception:
                print("Jarvis: Invalid calculation.")

        elif command == "help":
            print("""
===== JARVIS COMMANDS =====

hello       - Greet Jarvis
your name   - Ask Jarvis name
time        - Current time
date        - Today's date
news        - Latest world news
google      - Open Google
youtube     - Open YouTube
search      - Search anything
calculate   - Solve mathematics
exit        - Close Jarvis

==========================
""")

        elif command in ["exit", "quit", "bye"]:
            print("Jarvis: Goodbye!")
            break

        elif command == "":
            continue

        else:
            print("Jarvis: I don't understand. Type help.")


jarvis()
