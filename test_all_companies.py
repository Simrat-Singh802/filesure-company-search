
import search_engine
from collections import Counter


companies = search_engine.companies


def run_dataset_tests():

    total_companies = len(companies)

    current_name_pass = 0
    current_name_fail = []

    previous_name_pass = 0
    previous_name_fail = []

    registration_pass = 0
    registration_fail = []

    print("=" * 60)
    print("FILESURE - COMPLETE DATASET SEARCH TEST")
    print("=" * 60)

    print(f"\nTotal company records: {total_companies}")

    # ----------------------------------
    # TEST 1: CURRENT COMPANY NAMES
    # ----------------------------------

    print("\nTesting all current company names...")

    for _, row in companies.iterrows():

        query = row["name"]
        expected_number = row["company_number"]

        results = search_engine.search_companies(
            query,
            limit=total_companies
        )

        found_numbers = {
            result["company_number"]
            for result in results
        }

        if expected_number in found_numbers:
            current_name_pass += 1
        else:
            current_name_fail.append({
                "query": query,
                "company_number": expected_number
            })

    # ----------------------------------
    # TEST 2: PREVIOUS COMPANY NAMES
    # ----------------------------------

    print("Testing all available previous names...")

    previous_name_records = companies[
        companies["old_name"].astype(str).str.strip() != ""
    ]

    for _, row in previous_name_records.iterrows():

        query = row["old_name"]
        expected_number = row["company_number"]

        results = search_engine.search_companies(
            query,
            limit=total_companies
        )

        found_numbers = {
            result["company_number"]
            for result in results
        }

        if expected_number in found_numbers:
            previous_name_pass += 1
        else:
            previous_name_fail.append({
                "query": query,
                "company_number": expected_number
            })

    # ----------------------------------
    # TEST 3: REGISTRATION NUMBERS
    # ----------------------------------

    print("Testing all registration numbers...")

    for _, row in companies.iterrows():

        query = row["company_number"]
        expected_number = row["company_number"]

        results = search_engine.search_companies(
            query,
            limit=total_companies
        )

        found_numbers = {
            result["company_number"]
            for result in results
        }

        if expected_number in found_numbers:
            registration_pass += 1
        else:
            registration_fail.append({
                "query": query,
                "company_number": expected_number
            })

    # ----------------------------------
    # FINAL REPORT
    # ----------------------------------

    print("\n" + "=" * 60)
    print("TEST RESULTS")
    print("=" * 60)

    def show_result(label, passed, failed, total):

        percentage = (
            passed / total * 100
            if total > 0 else 100
        )

        print(f"\n{label}")
        print(f"Passed: {passed}")
        print(f"Failed: {len(failed)}")
        print(f"Coverage: {percentage:.2f}%")

        if failed:
            print("\nFailure examples:")

            for item in failed[:10]:
                print(item)

    show_result(
        "CURRENT NAME SEARCH",
        current_name_pass,
        current_name_fail,
        total_companies
    )

    show_result(
        "PREVIOUS NAME SEARCH",
        previous_name_pass,
        previous_name_fail,
        len(previous_name_records)
    )

    show_result(
        "REGISTRATION NUMBER SEARCH",
        registration_pass,
        registration_fail,
        total_companies
    )

    # ----------------------------------
    # DUPLICATE NAME INFORMATION
    # ----------------------------------

    print("\n" + "=" * 60)
    print("DATASET INFORMATION")
    print("=" * 60)

    duplicate_names = Counter(
        companies["name"].tolist()
    )

    duplicates = {
        name: count
        for name, count in duplicate_names.items()
        if count > 1
    }

    print(f"Unique current names: {len(duplicate_names)}")
    print(f"Names appearing multiple times: {len(duplicates)}")

    print("\nSample duplicate names:")

    for name, count in list(duplicates.items())[:10]:
        print(f"{name}: {count} records")

    # ----------------------------------
    # OVERALL SUMMARY
    # ----------------------------------

    total_passed = (
        current_name_pass
        + previous_name_pass
        + registration_pass
    )

    total_failed = (
        len(current_name_fail)
        + len(previous_name_fail)
        + len(registration_fail)
    )

    total_tests = (
        total_companies
        + len(previous_name_records)
        + total_companies
    )

    print("\n" + "=" * 60)
    print("OVERALL SUMMARY")
    print("=" * 60)

    print(f"Total tests: {total_tests}")
    print(f"Passed: {total_passed}")
    print(f"Failed: {total_failed}")

    overall_percentage = (
        total_passed / total_tests * 100
        if total_tests else 0
    )

    print(f"Overall coverage: {overall_percentage:.2f}%")

    print("\nDataset testing completed!")


if __name__ == "__main__":
    run_dataset_tests()
