
import json
import csv
import time
from app import generate_response, system_prompt


# Load test dataset
def load_test_cases():
    with open("test_cases.json", "r") as file:
        return json.load(file)


# Calculate keyword matching score
def evaluate_response(response, expected_keywords):

    response = response.lower().replace("-", "")
    matched_keywords = []

    for keyword in expected_keywords:
        normalized_keyword = keyword.lower().replace("-", "")

        if normalized_keyword in response:
            matched_keywords.append(keyword)

    score = len(matched_keywords) / len(expected_keywords)

    return score, matched_keywords


# Run evaluation
def main():

    test_cases = load_test_cases()
    results = []
    total_score = 0
    successful_tests = 0
    passed_tests = 0

    for test in test_cases:

        messages = [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": test["question"]
            }
        ]

        start_time = time.perf_counter()

        response = generate_response(messages)

        response_time = time.perf_counter() - start_time

        if response is None:
            score = 0
            matched_keywords = []
            status = "ERROR"
        else:
            successful_tests += 1

            score, matched_keywords = evaluate_response(
                response,
                test["expected_keywords"]
            )

            status = "PASS" if score >= 0.67 - 0.01 else "FAIL"

        total_score += score

        if status == "PASS":
            passed_tests += 1

        results.append({
            "id": test["id"],
            "category": test["category"],
            "question": test["question"],
            "response": response,
            "expected_keywords": ", ".join(
                test["expected_keywords"]
            ),
            "matched_keywords": ", ".join(
                matched_keywords
            ),
            "score": round(score * 100, 2),
            "response_time": round(response_time, 2),
            "status": status
        })

        print(
            f"Test {test['id']:02d} | "
            f"{test['category']} | "
            f"Score: {score * 100:.2f}% | "
            f"{status}"
        )

    # Calculate overall metrics
    average_score = total_score / len(test_cases) * 100

    pass_rate = passed_tests / len(test_cases) * 100

    # Save evaluation results
    with open(
        "evaluation_results.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n" + "=" * 50)
    print("EVALUATION SUMMARY")
    print("=" * 50)

    print(f"Total Tests: {len(test_cases)}")
    print(f"Successful Requests: {successful_tests}")
    print(f"Passed Tests: {passed_tests}")
    print(f"Average Keyword Score: {average_score:.2f}%")
    print(f"Pass Rate: {pass_rate:.2f}%")
    print("Results saved to evaluation_results.csv")


if __name__ == "__main__":
    main()
