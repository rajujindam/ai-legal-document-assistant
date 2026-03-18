import re

RISK_PATTERNS = [
    {
        "type": "Termination Clause",
        "pattern": r"terminate",
        "severity": "Medium"
    },
    {
        "type": "Short Notice Period",
        "pattern": r"\b30 days\b|\b15 days\b|\b7 days\b",
        "severity": "Medium"
    },
    {
        "type": "Payment Obligation",
        "pattern": r"shall pay|payment terms|amount of",
        "severity": "Low"
    },
    {
        "type": "Jurisdiction Risk",
        "pattern": r"governed by|laws of",
        "severity": "Low"
    },
    {
        "type": "Ambiguous Language",
        "pattern": r"sole discretion|as deemed necessary|without limitation",
        "severity": "High"
    }
]


def split_clauses(text):
    return re.split(r'\n|\.', text)

def analyze_risks(text: str):
    clauses = split_clauses(text)
    risks = []

    for rule in RISK_PATTERNS:
        found = False

        for clause in clauses:
            if rule["pattern"] and re.search(rule["pattern"], clause, re.IGNORECASE):
                risks.append({
                    "risk_type": rule["type"],
                    "severity": rule["severity"],
                    "clause": clause.strip()
                })
                found = True

        # Special case: governing law missing
        if rule["type"] == "Missing Governing Law":
            if not re.search(r"governed by|laws of", text, re.IGNORECASE):
                risks.append({
                    "risk_type": "Missing Governing Law",
                    "severity": "Low",
                    "clause": "Governing law clause not found"
                })

    return risks
