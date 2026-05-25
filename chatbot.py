def ask_agri_bot(question, disease_info):

    question = question.lower()

    disease_name = disease_info.get("name", "")
    cause = disease_info.get("cause", "")
    cure = disease_info.get("cure", "")

    # Cause
    if "cause" in question or "why" in question:
        return f"The detected disease is {disease_name}. Cause: {cause}"

    # Treatment
    elif "treatment" in question or "cure" in question:
        return f"Recommended treatment for {disease_name}: {cure}"

    # Prevention
    elif "prevent" in question or "prevention" in question:
        return (
            f"To prevent {disease_name}, regularly inspect leaves, "
            f"remove infected parts, maintain proper spacing, avoid "
            f"overwatering, and follow recommended fungicide practices."
        )

    # Symptoms
    elif "symptom" in question:
        return (
            f"{disease_name} usually shows symptoms related to: "
            f"{cause}"
        )

    # Default
    return (
        f"The detected disease is {disease_name}. "
        f"You can ask about cause, symptoms, treatment, or prevention."
    )