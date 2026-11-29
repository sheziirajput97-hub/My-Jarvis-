
import datetime
import webbrowser
import ast
import operator

# ==================================
#          MY JARVIS AI
#             VERSION 1.0
# ==================================

print("=" * 40)
print("       WELCOME TO MY JARVIS")
print("          YOUR AI ASSISTANT")
print("=" * 40)

name = input("\nWhat is your name? ")

print(f"\nHello {name}! I am Jarvis.")
print("Your personal assistant is ready!")
print("Type 'help' to see my commands.\n")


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

    tree = ast.parse(expression, mode="eval")
    return solve(tree)


def jarvis():

    while True:

        command = input("\nYou: ").lower().strip()

        if command in ["hello", "hi", "hey"]:
            print("Jarvis: Hello! How can I help you?")

        elif "your name" in command:
            print("Jarvis: My name is Jarvis.")

        elif "time" in command:
            current_time = datetime.datetime.now()
            print("Jarvis:", current_time.strftime("%I:%M %p"))

        elif "date" in command:
            today = datetime.date.today()
            print("Jarvis:", today.strftime("%d %B %Y"))

        elif "google" in command:
            print("Jarvis: Opening Google...")
            webbrowser.open("https://www.google.com")

        elif "youtube" in command:
            print("Jarvis: Opening YouTube...")
            webbrowser.open("https://www.youtube.com")

        elif command.startswith("search "):
            query = command.replace("search ", "", 1)
            print("Jarvis: Searching the internet...")
            webbrowser.open(
                "https://www.google.com/search?q=" + query.replace(" ", "+")
            )

        elif command.startswith("calculate "):
            expression = command.replace("calculate ", "", 1)
            try:
                answer = calculate(expression)
                print("Jarvis: The answer is", answer)
            except Exception:
                print("Jarvis: Sorry, invalid calculation.")

        elif "help" in command:
            print("""
JARVIS COMMANDS:

1. hello
2. your name
3. time
4. date
5. google
6. youtube
7. search [anything]
8. calculate [math expression]
9. exit
""")

        elif command in ["exit", "quit", "bye"]:
            print("Jarvis: Goodbye! Have a nice day.")
            break

        elif command == "":
            continue

        else:
            print("Jarvis: Sorry, I don't understand that command.")


jarvis()
      
