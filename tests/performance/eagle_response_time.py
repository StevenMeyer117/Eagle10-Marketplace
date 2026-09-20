import os
import sqlite3
import statistics
import tempfile
import time

from flaskr import create_app


# ---------------------------------------------------------
# Measurement configuration
# ---------------------------------------------------------

NUM_TEXTBOOKS = 1000
WARMUP_REQUESTS = 5
MEASURED_REQUESTS = 30


# ---------------------------------------------------------
# Create a temporary database
# ---------------------------------------------------------

temp_dir = tempfile.gettempdir()
database_path = os.path.join(temp_dir, "eagle_metrics.sqlite")

# Remove an old measurement database if one exists.
if os.path.exists(database_path):
    os.remove(database_path)

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

cursor.executescript(
    """
    CREATE TABLE User (
        id INTEGER PRIMARY KEY AUTOINCREMENT
    );

    CREATE TABLE Textbook (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        cost DECIMAL(10,2),
        seller_id INTEGER REFERENCES User(id)
    );

    CREATE TABLE Purchase (
        user_id INTEGER REFERENCES User(id),
        textbook_id INTEGER REFERENCES Textbook(id)
    );
    """
)

# Create one seller.
cursor.execute("INSERT INTO User DEFAULT VALUES;")
seller_id = cursor.lastrowid

# Create a controlled workload of 1,000 unsold textbooks.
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
# Create Eagle10 using the temporary database
# ---------------------------------------------------------

app = create_app(
    {
        "TESTING": True,
        "DATABASE": database_path,
    }
)

client = app.test_client()


# ---------------------------------------------------------
# Warm up the application
# ---------------------------------------------------------

for _ in range(WARMUP_REQUESTS):
    response = client.get("/purchase")

    if response.status_code != 200:
        raise RuntimeError(
            f"Warm-up request failed with HTTP {response.status_code}"
        )


# ---------------------------------------------------------
# Measure GET /purchase
# ---------------------------------------------------------

response_times_ms = []

for _ in range(MEASURED_REQUESTS):
    start_time = time.perf_counter()

    response = client.get("/purchase")

    end_time = time.perf_counter()

    if response.status_code != 200:
        raise RuntimeError(
            f"Measured request failed with HTTP {response.status_code}"
        )

    elapsed_ms = (end_time - start_time) * 1000
    response_times_ms.append(elapsed_ms)


# ---------------------------------------------------------
# Report results
# ---------------------------------------------------------

median_ms = statistics.median(response_times_ms)
mean_ms = statistics.mean(response_times_ms)
minimum_ms = min(response_times_ms)
maximum_ms = max(response_times_ms)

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