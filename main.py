import time
import sys
import os
import threading

from colorama import Fore, Style, init

init(autoreset = True)

#Loading Animation State
running = True
completed = False

def loading_animation():
    global running
    symbols = ["◐", "◓", "◑", "◒"]

    while running:
        for symbol in symbols:
            if not running:
                break

            sys.stdout.write(
                "\r" + Fore.RED +
                f" {symbol} AI Research Assistant is working..."
                +Style.RESET_ALL
            )

            sys.stdout.flush()
            time.sleep(0.15)
#Get user question
question = input("\nEnter your question: ")

print("/n")

#Start Loading Animation
loading_thread = threading.Thread(
    target = loading_animation
)

loading_thread.start()

#AI RESEARCH AREA
#

try:
    #Future Implementation

    #Temporary Simulation
    time.sleep(8)

    #Save report
    os.makedirs("reports",exist_ok=True)

    with open(
        "reports/reports.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            f"Research Question:\n{question}\n\n"
            "Research completed successfully"
        )

    completed = True

finally:

    #Stop Loading Animation
    running = False;
    loading_thread.join()

    #Green completion message
    if completed:
        sys.stdout.write(
            "\r"+Fore.GREEN+
            "✓ Research Completed Successfully!"
            +Style.RESET_ALL+"\n"
        )

        print(
            Fore.GREEN +
            "Your report is saved in the reports Folder."
        )