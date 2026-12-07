
import csv


def calculate_metrics(filename):

    with open(filename, "r", encoding="utf-8") as file:
        results = list(csv.DictReader(file))

    total_tests = len(results)

    passed_tests = sum(
        row["status"] == "PASS" for row in results
    )

    average_score = sum(
        float(row["score"]) for row in results
    ) / total_tests

    average_response_time = sum(
        float(row["response_time"]) for row in results
    ) / total_tests

    return {
        "total_tests": total_tests,
        "passed_tests": passed_tests,
        "pass_rate": passed_tests / total_tests * 100,
        "average_score": average_score,
        "average_response_time": average_response_time
    }


def main():

    baseline = calculate_metrics("baseline_results.csv")
    optimized = calculate_metrics("optimized_results.csv")

    pass_rate_change = (
        optimized["pass_rate"] - baseline["pass_rate"]
    )

    score_change = (
        optimized["average_score"] - baseline["average_score"]
    )

    relative_pass_improvement = (
        pass_rate_change / baseline["pass_rate"] * 100
    )

    relative_score_improvement = (
        score_change / baseline["average_score"] * 100
    )

    print("=" * 50)
    print("PROMPT OPTIMIZATION RESULTS")
    print("=" * 50)

    print("\nBaseline:")
    print(f"Passed Tests: {baseline['passed_tests']}")
    print(f"Pass Rate: {baseline['pass_rate']:.2f}%")
    print(f"Keyword Score: {baseline['average_score']:.2f}%")
    print(f"Average Latency: {baseline['average_response_time']:.2f}s")

    print("\nOptimized:")
    print(f"Passed Tests: {optimized['passed_tests']}")
    print(f"Pass Rate: {optimized['pass_rate']:.2f}%")
    print(f"Keyword Score: {optimized['average_score']:.2f}%")
    print(f"Average Latency: {optimized['average_response_time']:.2f}s")

    print("\nPerformance Improvement:")
    print(f"Pass Rate Change: {pass_rate_change:+.2f} pp")
    print(f"Keyword Score Change: {score_change:+.2f} pp")
    print(f"Relative Pass Improvement: {relative_pass_improvement:.2f}%")
    print(f"Relative Score Improvement: {relative_score_improvement:.2f}%")


if __name__ == "__main__":
    main()
