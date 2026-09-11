"""Tiny Day 1 experiment: examples -> learned rule -> new prediction.

This is intentionally not a real ML algorithm yet. It makes the core idea
visible using a very small security example.
"""

examples = [
    # (failed_retries, foreign_country, correct_answer)
    (0, False, "legit"),
    (1, False, "legit"),
    (5, False, "fraud"),
    (0, True, "fraud"),
    (6, True, "fraud"),
    (2, False, "legit"),
]

# Look only at legit examples and find the largest retry count that was safe.
largest_safe_retry_count = max(
    retries for retries, foreign, answer in examples if answer == "legit"
)

print(f"Examples examined: {len(examples)}")
print(f"Largest retry count seen in a legit login: {largest_safe_retry_count}")
print("Learned rule: foreign country OR retries above the safe count -> fraud")


def predict(failed_retries, foreign_country):
    """Use the pattern found in the examples on a new login."""
    if foreign_country or failed_retries > largest_safe_retry_count:
        return "fraud"
    return "legit"


new_login = (4, False)
print(
    f"New login: retries={new_login[0]}, foreign={new_login[1]} "
    f"-> {predict(*new_login)}"
)
