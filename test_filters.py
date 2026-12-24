
import search_engine

companies = search_engine.companies


def run_filter_tests():

    states = sorted(companies["state"].unique())
    statuses = sorted(companies["status"].unique())

    state_pass = 0
    state_fail = []

    status_pass = 0
    status_fail = []

    combination_pass = 0
    combination_fail = []

    total = len(companies)

    print("=" * 60)
    print("FILESURE - COMPLETE FILTER TEST")
    print("=" * 60)

    print(f"\nTotal company records: {total}")
    print(f"Unique states: {len(states)}")
    print(f"Unique statuses: {len(statuses)}")
    print(f"State-status combinations: {len(companies.groupby(['state', 'status']))}")

    # ----------------------------------
    # TEST 1: STATE FILTER
    # ----------------------------------

    print("\nTesting state filters...")

    for _, row in companies.iterrows():

        results = search_engine.search_companies(
            query=row["company_number"],
            state=row["state"],
            limit=total
        )

        found = [
            result["company_number"]
            for result in results
        ]

        if row["company_number"] in found and all(
            result["state"] == row["state"]
            for result in results
        ):
            state_pass += 1
        else:
            state_fail.append({
                "company_number": row["company_number"],
                "state": row["state"]
            })

    # ----------------------------------
    # TEST 2: STATUS FILTER
    # ----------------------------------

    print("Testing company status filters...")

    for _, row in companies.iterrows():

        results = search_engine.search_companies(
            query=row["company_number"],
            status=row["status"],
            limit=total
        )

        found = [
            result["company_number"]
            for result in results
        ]

        if row["company_number"] in found and all(
            result["status"] == row["status"]
            for result in results
        ):
            status_pass += 1
        else:
            status_fail.append({
                "company_number": row["company_number"],
                "status": row["status"]
            })

    # ----------------------------------
    # TEST 3: STATE + STATUS TOGETHER
    # ----------------------------------

    print("Testing combined state and status filters...")

    for _, row in companies.iterrows():

        results = search_engine.search_companies(
            query=row["company_number"],
            state=row["state"],
            status=row["status"],
            limit=total
        )

        found = [
            result["company_number"]
            for result in results
        ]

        if (
            row["company_number"] in found
            and all(
                result["state"] == row["state"]
                and result["status"] == row["status"]
                for result in results
            )
        ):
            combination_pass += 1
        else:
            combination_fail.append({
                "company_number": row["company_number"],
                "state": row["state"],
                "status": row["status"]
            })

    # ----------------------------------
    # TEST REPORT
    # ----------------------------------

    def show_result(title, passed, failed):

        print(f"\n{title}")
        print(f"Passed: {passed}")
        print(f"Failed: {len(failed)}")
        print(f"Coverage: {passed / total * 100:.2f}%")

        if failed:
            print("Failure examples:")
            for item in failed[:10]:
                print(item)

    print("\n" + "=" * 60)
    print("FILTER TEST RESULTS")
    print("=" * 60)

    show_result("STATE FILTER", state_pass, state_fail)
    show_result("STATUS FILTER", status_pass, status_fail)
    show_result(
        "COMBINED FILTER",
        combination_pass,
        combination_fail
    )

    # ----------------------------------
    # NEGATIVE FILTER TESTS
    # ----------------------------------

    print("\nTesting mismatched filters...")

    negative_pass = 0
    negative_fail = []

    for _, row in companies.iterrows():

        other_states = [
            state for state in states
            if state != row["state"]
        ]

        if other_states:
            wrong_state = other_states[0]

            results = search_engine.search_companies(
                query=row["company_number"],
                state=wrong_state,
                limit=total
            )

            if not results:
                negative_pass += 1
            else:
                negative_fail.append({
                    "company_number": row["company_number"],
                    "wrong_state": wrong_state
                })

        other_statuses = [
            status for status in statuses
            if status != row["status"]
        ]

        if other_statuses:
            wrong_status = other_statuses[0]

            results = search_engine.search_companies(
                query=row["company_number"],
                status=wrong_status,
                limit=total
            )

            if not results:
                negative_pass += 1
            else:
                negative_fail.append({
                    "company_number": row["company_number"],
                    "wrong_status": wrong_status
                })

    negative_total = (
        2 * total
        if len(states) > 1 and len(statuses) > 1
        else negative_pass + len(negative_fail)
    )

    show_negative = (
        negative_pass / negative_total * 100
        if negative_total else 0
    )

    print(f"Negative tests passed: {negative_pass}")
    print(f"Negative tests failed: {len(negative_fail)}")
    print(f"Negative test coverage: {show_negative:.2f}%")

    if negative_fail:
        print("Negative failure examples:")
        for item in negative_fail[:10]:
            print(item)

    print("\n" + "=" * 60)
    print("FINAL SUMMARY")
    print("=" * 60)

    total_passed = (
        state_pass
        + status_pass
        + combination_pass
        + negative_pass
    )

    total_failed = (
        len(state_fail)
        + len(status_fail)
        + len(combination_fail)
        + len(negative_fail)
    )

    total_tests = (
        total * 3
        + negative_pass
        + len(negative_fail)
    )

    print(f"Total tests: {total_tests}")
    print(f"Passed: {total_passed}")
    print(f"Failed: {total_failed}")

    if total_tests:
        print(
            f"Overall coverage: "
            f"{total_passed / total_tests * 100:.2f}%"
        )

    print("\nFilter testing completed!")


if __name__ == "__main__":
    run_filter_tests()
