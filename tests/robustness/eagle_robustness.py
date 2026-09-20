import os
import sqlite3
import tempfile

from flaskr import create_app


# ---------------------------------------------------------
# Create a temporary database
# ---------------------------------------------------------

temp_dir = tempfile.gettempdir()
database_path = os.path.join(temp_dir, "eagle_robustness.sqlite")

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

# Create known baseline data.
cursor.execute("INSERT INTO User DEFAULT VALUES;")
seller_id = cursor.lastrowid

cursor.execute(
    """
    INSERT INTO Textbook (title, cost, seller_id)
    VALUES (?, ?, ?);
    """,
    ("Robustness Test Textbook", 50.00, seller_id),
)

textbook_id = cursor.lastrowid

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
# Helper functions
# ---------------------------------------------------------

results = []


def record_result(number, description, passed, details=""):
    results.append(
        {
            "number": number,
            "description": description,
            "passed": passed,
            "details": details,
        }
    )


def textbook_count():
    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM Textbook;")
    count = cursor.fetchone()[0]
    connection.close()
    return count


def run_request_test(number, description, request_function):
    """
    A request-based robustness test passes when the application handles
    the exceptional input without an unhandled exception or server error.
    """

    try:
        response = request_function()

        if response.status_code >= 500:
            record_result(
                number,
                description,
                False,
                f"HTTP {response.status_code}",
            )
        else:
            record_result(
                number,
                description,
                True,
                f"HTTP {response.status_code}",
            )

    except Exception as error:
        record_result(
            number,
            description,
            False,
            f"{type(error).__name__}: {error}",
        )


# ---------------------------------------------------------
# Robustness test cases
# ---------------------------------------------------------

# 1. /review with nonnumeric User ID
run_request_test(
    1,
    "/review rejects nonnumeric User ID",
    lambda: client.get("/review?user-id=abc"),
)

# 2. /review with nonexistent User ID
run_request_test(
    2,
    "/review handles nonexistent User ID",
    lambda: client.get("/review?user-id=9999"),
)

# 3. /review with negative User ID
run_request_test(
    3,
    "/review handles negative User ID",
    lambda: client.get("/review?user-id=-1"),
)

# 4. /payment with nonnumeric textbook ID
run_request_test(
    4,
    "/payment rejects nonnumeric textbook ID",
    lambda: client.get("/payment?textbook-id=abc"),
)

# 5. /payment with missing textbook ID
run_request_test(
    5,
    "/payment handles missing textbook ID",
    lambda: client.get("/payment"),
)

# 6. /payment with nonexistent textbook ID
run_request_test(
    6,
    "/payment handles nonexistent textbook ID",
    lambda: client.get("/payment?textbook-id=9999"),
)

# 7. /successful-transaction with nonnumeric User ID
run_request_test(
    7,
    "/successful-transaction rejects nonnumeric User ID",
    lambda: client.post(
        "/successful-transaction",
        data={
            "user-id": "abc",
            "textbook-id": str(textbook_id),
        },
    ),
)

# 8. /successful-transaction with missing User ID
run_request_test(
    8,
    "/successful-transaction handles missing User ID",
    lambda: client.post(
        "/successful-transaction",
        data={
            "textbook-id": str(textbook_id),
        },
    ),
)

# 9. /successful-transaction with nonexistent User ID
run_request_test(
    9,
    "/successful-transaction handles nonexistent User ID",
    lambda: client.post(
        "/successful-transaction",
        data={
            "user-id": "9999",
            "textbook-id": str(textbook_id),
        },
    ),
)

# 10. /sell with nonexistent seller
before_count = textbook_count()

try:
    response = client.post(
        "/sell",
        data={
            "seller-id": "9999",
            "title": "Invalid Seller Book",
            "cost": "25.00",
        },
    )

    after_count = textbook_count()

    passed = response.status_code < 500 and after_count == before_count

    record_result(
        10,
        "/sell rejects nonexistent seller without inserting textbook",
        passed,
        f"HTTP {response.status_code}; textbook count {before_count} -> {after_count}",
    )

except Exception as error:
    record_result(
        10,
        "/sell rejects nonexistent seller without inserting textbook",
        False,
        f"{type(error).__name__}: {error}",
    )

# 11. /sell with nonnumeric cost
before_count = textbook_count()

try:
    response = client.post(
        "/sell",
        data={
            "seller-id": str(seller_id),
            "title": "Invalid Cost Book",
            "cost": "abc",
        },
    )

    after_count = textbook_count()

    passed = response.status_code < 500 and after_count == before_count

    record_result(
        11,
        "/sell rejects nonnumeric cost without inserting textbook",
        passed,
        f"HTTP {response.status_code}; textbook count {before_count} -> {after_count}",
    )

except Exception as error:
    record_result(
        11,
        "/sell rejects nonnumeric cost without inserting textbook",
        False,
        f"{type(error).__name__}: {error}",
    )

# 12. /sell with missing title
before_count = textbook_count()

try:
    response = client.post(
        "/sell",
        data={
            "seller-id": str(seller_id),
            "cost": "25.00",
        },
    )

    after_count = textbook_count()

    passed = response.status_code < 500 and after_count == before_count

    record_result(
        12,
        "/sell rejects missing title without inserting textbook",
        passed,
        f"HTTP {response.status_code}; textbook count {before_count} -> {after_count}",
    )

except Exception as error:
    record_result(
        12,
        "/sell rejects missing title without inserting textbook",
        False,
        f"{type(error).__name__}: {error}",
    )


# ---------------------------------------------------------
# Report results
# ---------------------------------------------------------

failures = sum(1 for result in results if not result["passed"])
total_tests = len(results)

failure_rate = (failures / total_tests) * 100


print()
print("Eagle10 Robustness Measurement")
print("------------------------------")

for result in results:
    status = "PASS" if result["passed"] else "FAIL"

    print(
        f"{result['number']:>2}. {status} - "
        f"{result['description']}"
    )

    if result["details"]:
        print(f"    {result['details']}")

print()
print(f"Robustness tests executed: {total_tests}")
print(f"Robustness failures:       {failures}")
print(f"Robustness failure rate:   {failure_rate:.2f}%")