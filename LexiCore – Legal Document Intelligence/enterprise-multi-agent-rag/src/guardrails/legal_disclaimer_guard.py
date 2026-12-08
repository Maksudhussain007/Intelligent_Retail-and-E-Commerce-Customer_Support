DISCLAIMER = ("AI-assisted information only; not legal advice. No attorney-client relationship is created. "
              "Have a qualified attorney or compliance professional review decisions and source materials.")
def with_disclaimer(answer: str) -> str:
    return f"{answer.strip()}\n\n{DISCLAIMER}"
