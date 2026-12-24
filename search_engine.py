
import pandas as pd
import re
from rapidfuzz import fuzz


# Common legal suffixes that do not distinguish company identities
LEGAL_SUFFIXES = {
    "private", "limited", "pvt", "ltd",
    "llp", "opc"
}


# Load company dataset
def load_companies():

    df = pd.read_csv("companies.csv").fillna("")

    text_columns = [
        "name",
        "old_name",
        "company_number",
        "state",
        "status"
    ]

    for column in text_columns:
        df[column] = df[column].astype(str).str.strip()

    return df


companies = load_companies()


# Normalize text
def normalize_text(text):

    text = str(text).lower().strip()
    text = re.sub(r"[^a-z0-9]+", " ", text)

    return " ".join(text.split())


# Remove common legal suffixes for core-name comparison
def get_core_tokens(text):

    tokens = normalize_text(text).split()

    return [
        token for token in tokens
        if token not in LEGAL_SUFFIXES
    ]


# Compare query tokens with target tokens one-to-one


def token_match_score(query, target):

    query_tokens = get_core_tokens(query)
    target_tokens = get_core_tokens(target)

    if not query_tokens or not target_tokens:
        return 0

    if query_tokens == target_tokens:
        return 100

    available_tokens = target_tokens.copy()
    matched_scores = []

    for query_token in query_tokens:

        if not available_tokens:
            matched_scores.append(0)
            continue

        scores = [
            fuzz.ratio(query_token, target_token)
            for target_token in available_tokens
        ]

        best_index = scores.index(max(scores))
        best_score = scores[best_index]

        if best_score < 80:
            return 0

        matched_scores.append(best_score)
        available_tokens.pop(best_index)

    average_score = sum(matched_scores) / len(matched_scores)

    # Extra target words receive a smaller penalty
    if len(target_tokens) > len(query_tokens):
        coverage = len(query_tokens) / len(target_tokens)
        final_score = average_score * (0.8 + 0.2 * coverage)
    else:
        final_score = average_score

    return final_score




# Calculate matching score

def calculate_match(query, current_name, old_name):

    query = normalize_text(query)
    current_name = normalize_text(current_name)
    old_name = normalize_text(old_name)

    # Exact current name
    if query == current_name:
        return 100, "Current Name"

    # Exact previous name
    if old_name and query == old_name:
        return 100, "Previous Name"

    current_score = token_match_score(query, current_name)

    old_score = 0

    if old_name:
        old_score = token_match_score(query, old_name)

    # Give preference to a company whose complete core name
    # has the same number of meaningful words as the query.
    query_tokens = get_core_tokens(query)

    current_tokens = get_core_tokens(current_name)

    if len(query_tokens) == len(current_tokens):
        current_score += 2

    if old_name:
        old_tokens = get_core_tokens(old_name)

        if len(query_tokens) == len(old_tokens):
            old_score += 2

    # Keep scores within 100
    current_score = min(current_score, 100)
    old_score = min(old_score, 100)

    if current_score >= old_score:
        return current_score, "Current Name"

    return old_score, "Previous Name"

# Main search function
def search_companies(query, state="", status="", limit=50):

    query = normalize_text(query)

    if not query:
        return []

    results = []

    filtered = companies.copy()

    # Apply state filter
    if state:
        filtered = filtered[
            filtered["state"].apply(normalize_text)
            == normalize_text(state)
        ]

    # Apply status filter
    if status:
        filtered = filtered[
            filtered["status"].apply(normalize_text)
            == normalize_text(status)
        ]

    # Search company records
    for _, row in filtered.iterrows():

        company_name = row["name"]
        old_name = row["old_name"]
        company_number = normalize_text(row["company_number"])

        # Exact registration number
        if query == company_number:

            score = 100
            matched_field = "Company Number"

        # Partial registration number
        elif (
            len(query) >= 8
            and query in company_number
        ):

            score = 90
            matched_field = "Company Number"

        else:

            score, matched_field = calculate_match(
                query,
                company_name,
                old_name
            )

        if score >= 78:

            result = row.to_dict()

            result["match_score"] = round(score, 2)
            result["matched_field"] = matched_field

            results.append(result)

    # Highest scores first
    results.sort(
    key=lambda x: (
        x["match_score"],
        -len(x["name"])
    ),
    reverse=True
)

    return results[:limit]
