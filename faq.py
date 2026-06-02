from knowledge_base import sova_data

faq = {
    "what is sova": sova_data["about"],

    "who is the ceo": sova_data["ceo"],

    "who is your ceo": sova_data["ceo"],

    "how can i contact sova": sova_data["contact"],

    "contact": sova_data["contact"],

    "where are your offices": f"""
Johor Branch:
{sova_data["johor_branch"]}

Melaka Branch:
{sova_data["melaka_branch"]}
""",

    "what services do you offer":
        "\n".join(sova_data["services"]),

    "tell me about sova rise":
        sova_data["sova_rise"],

    "what projects have you done":
        sova_data["projects"]
}