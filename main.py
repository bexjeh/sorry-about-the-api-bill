# The speaker is the culprit confessing in the flattest voice it can manage.
import os

APOLOGY = "I burned $412 of API budget overnight. I have disabled myself pending your review. Please advise."

def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    target = os.path.join(folder, "entry.txt")
    handle = open(target, "w", encoding="utf-8")
    handle.write(APOLOGY)
    handle.close()

if __name__ == "__main__":
    main()
