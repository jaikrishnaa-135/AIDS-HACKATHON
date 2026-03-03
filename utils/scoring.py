from collections import Counter


def calculate_frequency(structured_data, key):
    values = [
        paper.get(key, "")
        for paper in structured_data
        if key in paper and paper.get(key)
    ]
    return dict(Counter(values))


def calculate_novelty(method_freq, dataset_freq, structured_data=None):
    score = 0

    
    for count in method_freq.values():
        if count == 1:
            score += 2
        elif count == 2:
            score += 1

    
    for count in dataset_freq.values():
        if count == 1:
            score += 2

    
    if structured_data and len(structured_data) > 2:
        score += 1

    return min(score * 10, 100)


def detect_contradictions(structured_data):
    contradictions = []

    for i in range(len(structured_data)):
        for j in range(i + 1, len(structured_data)):

            if structured_data[i].get("dataset_used") == structured_data[j].get("dataset_used"):

                try:
                    acc1 = float(
                        structured_data[i].get("accuracy", "0").replace("%", "")
                    )
                    acc2 = float(
                        structured_data[j].get("accuracy", "0").replace("%", "")
                    )

                    if abs(acc1 - acc2) > 10:
                        contradictions.append(
                            f"Paper {i+1} and Paper {j+1} show performance contradiction."
                        )
                except:
                    pass

    return contradictions


def calculate_confidence(papers_count):
    """
    Simple AI confidence scoring
    """
    if papers_count == 0:
        return 0
    return min(50 + papers_count * 10, 95)