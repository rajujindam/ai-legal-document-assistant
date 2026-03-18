def generate_clause(clause_type: str, text: str):
    text_lower = text.lower()

    if clause_type == "termination":
        return (
            "Either party may terminate this Agreement by providing a written notice "
            "of 30 days to the other party, subject to applicable breach conditions."
        )

    if clause_type == "payment":
        if "₹" in text or "rs" in text_lower or "amount" in text_lower:
            return (
                "The payment shall be made in accordance with the amount specified in "
                "the agreement within the agreed timeline."
            )
        return "Payment terms shall be mutually agreed upon in writing."

    if clause_type == "governing_law":
        if "india" in text_lower:
            return "This Agreement shall be governed by and construed in accordance with the laws of India."
        return "This Agreement shall be governed by the applicable jurisdiction."

    return "Unsupported clause type."
