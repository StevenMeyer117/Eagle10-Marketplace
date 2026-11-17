""" Handles operations for sell page. """

def create_listing(connection, seller_id, title, cost):
    """
    Create a textbook listing for an existing seller.

    Return True if the listing is created and False if the seller
    does not exist or the cost is less than $0.01.
    """
    if cost < 0.01:
        return False

    cursor = connection.cursor()

    select_user_query = """
    SELECT id
    FROM User
    WHERE id = ?;
    """

    cursor.execute(select_user_query, [seller_id])
    seller = cursor.fetchone()

    if seller is None:
        return False

    insert_textbook_query = """
    INSERT INTO Textbook (title, cost, seller_id)
    VALUES (?, ?, ?);
    """

    cursor.execute(
        insert_textbook_query,
        [title, cost, seller_id],
    )
    connection.commit()

    return True
