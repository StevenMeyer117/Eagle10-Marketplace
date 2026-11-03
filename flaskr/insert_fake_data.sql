INSERT INTO User (username, password_hash)
VALUES ('user1', 'scrypt:32768:8:1$GHpO3fPAbpmj3TwJ$02ad5077c2db4f048c8b4fd3305fd2aec70101d3838f21305f6af53d00af9e493efef1a89275706e64c0271f8fa0b17b009e05d36708bfd40a8b96e5f2e0b57e');

INSERT INTO User (username, password_hash)
VALUES ('user2', 'scrypt:32768:8:1$lToyl2avvD3MI7YX$a9459efc87ca99602d466887474f6bc3a0da144dec9bcac778741986fa41afd7cc8beecc87a27aa54fe24984265c9092ef4c73ec7874c8073cdadd420a0c9c31');

INSERT INTO User (username, password_hash)
VALUES ('user3', 'scrypt:32768:8:1$lobiir8AAcTWZZLW$23e9006539fa085de931607510410530bf1db2f4894fa86e79b965f593366682f4aed7a8fb87d0c651ff2c18e683fe1d469bd70ca9bb5094beea2614d7fe38ea');

INSERT INTO User (username, password_hash)
VALUES ('user4', 'scrypt:32768:8:1$jNbbhasVw3SDtgkg$f7b914368a185c75712393129a0a5bed6aca6f1964f8a15077f6cc622967c250fb35e58eabdc44506e44cb687c20e5c793bfa23b2c11b6b13a2f0055594d4bf2');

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
