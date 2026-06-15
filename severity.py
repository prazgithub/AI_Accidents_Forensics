def calculate_severity(result):

    score = 0

    total_vehicles = (
        result["cars"]
        + result["bikes"]
        + result["trucks"]
        + result["buses"]
    )

    if total_vehicles >= 2:
        score += 20

    if result["persons"] >= 1:
        score += 10

    if score == 0:
        level = "NO ACCIDENT DETECTED 🟢"

    elif score < 30:
        level = "LOW 🟡"

    else:
        level = "HIGH 🔴"

    return score, level