INSERT INTO User VALUES (NULL, 100.00);
INSERT INTO User VALUES (NULL, 100.00);
INSERT INTO User VALUES (NULL, 100.00);
INSERT INTO User VALUES (NULL, 100.00);

INSERT INTO Textbook (title, cost, seller_id)
VALUES ('Cryptography Theory & Practice', 90.00, 1);

INSERT INTO Textbook (title, cost, seller_id)
VALUES ('Introduction to Algorithms', 120.50, 2);

INSERT INTO Textbook (title, cost, seller_id)
VALUES ('Operating System Concepts', 105.75, 3);

INSERT INTO Textbook (title, cost, seller_id)
VALUES ('Computer Networks', 98.00, 4);

INSERT INTO Textbook (title, cost, seller_id)
VALUES ('Introduction to Algorithms', 89.50, 1);

INSERT INTO Textbook (title, cost, seller_id)
VALUES ('Database System Concepts', 112.25, 2);

INSERT INTO Textbook (title, cost, seller_id)
VALUES ('Operating System Principles', 76.99, 3);

INSERT INTO Purchase (user_id, textbook_id) VALUES (1,3);
INSERT INTO Purchase (user_id, textbook_id) VALUES (1,2);
INSERT INTO Purchase (user_id, textbook_id) VALUES (4,5);