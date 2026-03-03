import json
from concurrent.futures import ThreadPoolExecutor
from services.llm_service import call_llm


REQUIRED_FIELDS = [
    "problem_statement",
    "methodology",
    "dataset_used",
    "evaluation_metrics",
    "accuracy",
    "limitations",
]


def validate_structure(parsed):
    """
    Ensure all required fields exist.
    Fill missing ones with 'Not specified'.
    """
    for field in REQUIRED_FIELDS:
        if field not in parsed:
            parsed[field] = "Not specified"
    return parsed


def compute_strength_score(parsed):
    """
    Simple heuristic to measure evidence strength.
    """
    score = 0

    if parsed["dataset_used"] not in ["", "Not specified"]:
        score += 1

    if parsed["evaluation_metrics"] not in ["", "Not specified"]:
        score += 1

    if parsed["accuracy"] not in ["", "Not specified"]:
        score += 1

    return score  # max = 3


def analyze_single_paper(paper):
    """Analyze a single paper using LLM and clean result."""
    prompt = f"""Analyze this research abstract and return STRICT VALID JSON only. No extras.

Title: {paper['title']}
Abstract: {paper['summary']}

Return ONLY this JSON (use "Not specified" for missing fields):
{{"problem_statement":"","methodology":"","dataset_used":"","evaluation_metrics":"","accuracy":"","limitations":""}}"""

    response = call_llm(prompt)

    try:
        parsed = json.loads(response)
    except json.JSONDecodeError:
        try:
            cleaned = response.strip()
            if "```" in cleaned:
                cleaned = cleaned.split("```")[1]
                if cleaned.startswith("json"):
                    cleaned = cleaned[4:]
            if "{" in cleaned:
                cleaned = "{" + cleaned.split("{", 1)[1]
            if "}" in cleaned:
                cleaned = cleaned.rsplit("}", 1)[0] + "}"
            parsed = json.loads(cleaned)
        except:
            parsed = {field: "Parsing error" for field in REQUIRED_FIELDS}

    parsed = validate_structure(parsed)
    parsed["evidence_strength_score"] = compute_strength_score(parsed)
    parsed["title"] = paper['title']
    return parsed


def analyze_papers(papers):
    """
    Parallelized paper analysis — one LLM call per paper, all concurrent.
    """
    with ThreadPoolExecutor(max_workers=8) as executor:
        analyzed = list(executor.map(analyze_single_paper, papers))
    return analyzed

