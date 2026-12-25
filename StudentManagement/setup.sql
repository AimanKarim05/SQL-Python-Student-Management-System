CREATE TABLE IF NOT EXISTS Students (
    ID INTEGER PRIMARY KEY,
    Name TEXT,
    Age INTEGER,
    Grade INTEGER,
    Program TEXT
);
INSERT OR IGNORE INTO Students VALUES
(1, 'Adam', 20, 85, 'Computer Science'),
(2, 'Sarah', 22, 92, 'Psychology'),
(3, 'John', 19, 58, 'Computer Science'),
(4, 'Emily', 21, 76, 'Business'),
(5, 'Michael', 23, 45, 'Business'),
(6, 'David', 20, 88, 'Computer Science'),
(7, 'Jessica', 19, 95, 'Psychology'),
(8, 'Ryan', 22, 67, 'Computer Science'),
(9, 'Olivia', 21, 73, 'Business'),
(10, 'Daniel', 24, 52, 'Psychology');
