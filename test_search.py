
from search_engine import search_companies


def display_results(query, results):
    print("\n" + "=" * 75)
    print(f"SEARCH QUERY: {query}")
    print("=" * 75)

    print(f"Total results found: {len(results)}")

    if not results:
        print("No matching companies found.")
        return

    for index, company in enumerate(results[:5], start=1):
        print(f"\nResult {index}")
        print("-" * 50)

        print("Company Name     :", company["name"])
        print("Company Number   :", company["company_number"])
        print("Previous Name    :", company["old_name"] or "Not available")
        print("State            :", company["state"])
        print("Status           :", company["status"])
        print("Incorporated     :", company["incorporated"])
        print("Paid-up Capital  :", company["paid_up_capital_inr"])
        print("Match Score      :", round(company["match_score"], 2))
        print("Matched Field    :", company["matched_field"])


# Different search scenarios
test_queries = [
    "Chandika Textiles Private Limited",
    "Chandika Textile",
    "Bluepeak Infra Inda Limited",
    "Kaveriya Tradng",
    "U63241UP2023PTC100000",
    "XYZ Unknown Company",
    "",
]

# Run search tests
for query in test_queries:

    results = search_companies(
        query=query,
        limit=10
    )

    display_results(query, results)


# Test state and status filters
print("\n\nFILTER TEST")
print("=" * 75)

filtered_results = search_companies(
    query="Chandika Textiles",
    state="Uttar Pradesh",
    status="Strike Off",
    limit=10
)

display_results(
    "Chandika Textiles | Uttar Pradesh | Strike Off",
    filtered_results
)

from search_engine import normalize_text, get_core_tokens
from rapidfuzz import fuzz

query = "Bluepeak Infra Inda Limited"
target = "Bluepeak Infra India Limited"

query_tokens = get_core_tokens(query)
target_tokens = get_core_tokens(target)

print("\nQuery tokens:", query_tokens)
print("Target tokens:", target_tokens)

for q in query_tokens:
    scores = [(t, fuzz.ratio(q, t)) for t in target_tokens]
    print(q, "=>", scores)

from search_engine import companies, calculate_match

print("\n--- KAVERIYA DIAGNOSTIC ---")

for _, row in companies.iterrows():

    if "Kaveriya Trading" in row["name"]:

        score, field = calculate_match(
            "Kaveriya Trading",
            row["name"],
            row["old_name"]
        )

        print(
            row["name"],
            "|",
            row["company_number"],
            "| Score:",
            round(score, 2)
        )


print("\n--- BLUEPEAK DIAGNOSTIC ---")

for _, row in companies.iterrows():

    if "Bluepeak Infra" in row["name"]:

        score, field = calculate_match(
            "Bluepeak Infra Inda Limited",
            row["name"],
            row["old_name"]
        )

        print(
            row["name"],
            "|",
            row["company_number"],
            "| Score:",
            round(score, 2)
        )
