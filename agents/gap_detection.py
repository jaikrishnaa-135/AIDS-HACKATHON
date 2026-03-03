from collections import Counter, defaultdict
from services.llm_service import call_llm


def detect_gaps(structured_data):
    """
    Perform statistical gap analysis on structured research papers.
    """

    recurring_limitations = []
    methods = []
    datasets = []
    missing_fields = defaultdict(int)

    for paper in structured_data:

        # Limitations
        if paper.get("limitations"):
            recurring_limitations.append(paper["limitations"])
        else:
            missing_fields["limitations"] += 1

        # Methodology
        if paper.get("methodology"):
            methods.append(paper["methodology"])
        else:
            missing_fields["methodology"] += 1

        # Dataset
        if paper.get("dataset_used"):
            datasets.append(paper["dataset_used"])
        else:
            missing_fields["dataset_used"] += 1

        # Evaluation metrics
        if not paper.get("evaluation_metrics"):
            missing_fields["evaluation_metrics"] += 1

        # Accuracy
        if not paper.get("accuracy"):
            missing_fields["accuracy"] += 1

    # Frequency-based analysis
    limitation_freq = Counter(recurring_limitations)
    method_freq = Counter(methods)
    dataset_freq = Counter(datasets)

    # Under-explored methods (used only once)
    under_explored_methods = [
        method for method, count in method_freq.items() if count == 1
    ]

    # Risk scoring heuristic
    total_papers = len(structured_data)

    if missing_fields["evaluation_metrics"] > total_papers / 2:
        risk_level = "High"
    elif missing_fields["accuracy"] > 0:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "recurring_limitations": dict(limitation_freq),
        "method_frequency": dict(method_freq),
        "dataset_frequency": dict(dataset_freq),
        "under_explored_methods": under_explored_methods,
        "missing_field_counts": dict(missing_fields),
        "overall_risk_level": risk_level,
    }


def detect_gaps_with_summary(structured_data):
    """
    Hybrid approach:
    1. Statistical gap detection
    2. LLM-generated executive summary
    """

    stats = detect_gaps(structured_data)

    # Format stats cleanly for LLM
    formatted_stats = f"""
    Recurring Limitations: {stats['recurring_limitations']}

    Method Frequency: {stats['method_frequency']}

    Dataset Frequency: {stats['dataset_frequency']}

    Under-explored Methods: {stats['under_explored_methods']}

    Missing Field Counts: {stats['missing_field_counts']}

    Overall Risk Level: {stats['overall_risk_level']}
    """

    prompt = f"""
    You are a senior research intelligence analyst.

    Based on the following statistical gap analysis:

    {formatted_stats}

    Provide:
    - Key recurring limitations
    - Major research gaps
    - Under-explored opportunities
    - Overall research ecosystem risk
    - Strategic future research directions

    Return a clean executive summary in bullet format.
    """

    narrative = call_llm(prompt)

    return {
        "statistical_analysis": stats,
        "executive_summary": narrative
    }