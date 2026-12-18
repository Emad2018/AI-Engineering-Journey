CREATE TABLE IF NOT EXISTS Authors (
    author_id INTEGER PRIMARY KEY, 
    name TEXT, 
    birth_year INTEGER
); 

CREATE TABLE IF NOT EXISTS Books (
    book_id INTEGER PRIMARY KEY, 
    title TEXT, 
    author_id INTEGER REFERENCES Authors(author_id), 
    price REAL
); 

CREATE TABLE IF NOT EXISTS Sales (
    sale_id INTEGER PRIMARY KEY, 
    book_id INTEGER REFERENCES Books(book_id), 
    sale_date TEXT, 
    quantity INTEGER
);
