import json
import sqlite3
import statistics
import time


# ---------------------------------------------------------
# Measurement configuration
# ---------------------------------------------------------

NUM_TEXTBOOKS = 1000
WARMUP_REQUESTS = 5
MEASURED_REQUESTS = 30


# ---------------------------------------------------------
# Performance database setup
# ---------------------------------------------------------

def populate_performance_database(database_path):
    """
    Populate the test database with a controlled textbook workload.
    """
    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()

    # Create one seller for all performance-test textbooks.
    cursor.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("perfuser", "test-password-hash")
    )
    seller_id = cursor.lastrowid

    # Create a controlled workload of unsold textbooks.
    textbooks = [
        (f"Performance Test Textbook {number}", 50.00, seller_id)
        for number in range(1, NUM_TEXTBOOKS + 1)
    ]

    cursor.executemany(
        """
        INSERT INTO Textbook (title, cost, seller_id)
        VALUES (?, ?, ?);
        """,
        textbooks,
    )

    connection.commit()
    connection.close()


# ---------------------------------------------------------
# Response-time measurement
# ---------------------------------------------------------

def test_response_time(app, client):
    """
    Measure the response time of the purchase page.
    """
    database_path = app.config["DATABASE"]
    populate_performance_database(database_path)

    # Warm up the application before collecting measurements.
    for _ in range(WARMUP_REQUESTS):
        response = client.get("/purchase")
        assert response.status_code == 200

    # Measure the response time of each request.
    response_times_ms = []

    for _ in range(MEASURED_REQUESTS):
        start_time = time.perf_counter()
        response = client.get("/purchase")
        end_time = time.perf_counter()

        assert response.status_code == 200

        elapsed_ms = (end_time - start_time) * 1000
        response_times_ms.append(elapsed_ms)

    # Calculate summary statistics for the measured requests.
    median_ms = statistics.median(response_times_ms)
    mean_ms = statistics.mean(response_times_ms)
    minimum_ms = min(response_times_ms)
    maximum_ms = max(response_times_ms)

    with open("response-time-report.json", "w") as json_file:
        json.dump({"median_response_time_ms": median_ms}, json_file)

    print()
    print("Eagle10 Response-Time Measurement")
    print("---------------------------------")
    print(f"Textbooks in database: {NUM_TEXTBOOKS}")
    print(f"Warm-up requests:       {WARMUP_REQUESTS}")
    print(f"Measured requests:      {MEASURED_REQUESTS}")
    print()
    print(f"Median response time:   {median_ms:.3f} ms")
    print(f"Mean response time:     {mean_ms:.3f} ms")
    print(f"Minimum response time:  {minimum_ms:.3f} ms")
    print(f"Maximum response time:  {maximum_ms:.3f} ms")
