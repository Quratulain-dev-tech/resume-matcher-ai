import random


def generate_candidate(seed=42):
    rng = random.Random(seed)
    return {
        "candidate_id": "C001",
        "city": rng.choice(["Sargodha", "Lahore", "Karachi"]),
        "years_exp": 0,
        "raw_skills": ["python ", "SQL"],
        "resume_text": "Fresh graduate with a project in Python and SQL.",
    }


if __name__ == "__main__":
    print(generate_candidate())
