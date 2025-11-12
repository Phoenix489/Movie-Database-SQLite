import sqlite3 

# Define connection and cursor

conn = sqlite3.connect('movie_ratings.db')
c = conn.cursor()

# Remove existing tables to prevent duplicates / for demonstration purposes and rerun capabilities
c.execute("DROP TABLE IF EXISTS Ratings")
c.execute("DROP TABLE IF EXISTS Movies")
c.execute("DROP TABLE IF EXISTS Users")

# Create Users, Movies, Ratings tables
user_command = """CREATE TABLE IF NOT EXISTS
Users(user_id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT NOT NULL, email TEXT)"""

movie_command = """CREATE TABLE IF NOT EXISTS
Movies(movie_id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, release_year INTEGER, genre TEXT)"""

rating_command = """CREATE TABLE IF NOT EXISTS
Ratings(rating_id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, movie_id INTEGER, 
rating INTEGER, FOREIGN KEY (user_id) REFERENCES Users(user_id), FOREIGN KEY (movie_id) REFERENCES Movies(movie_id))"""

# Execute each one separately because I learned you can not do multiple in one execute.
c.execute(user_command)
c.execute(movie_command)
c.execute(rating_command)

# Add to Users Table
c.execute("INSERT INTO Users (username, email) VALUES (?, ?)", ("phiphi", "chaka3900@gmail.com"))
c.execute("INSERT INTO Users (username, email) VALUES (?, ?)", ("TaterTot", "salsarage312@gmail.com"))
c.execute("INSERT INTO Users (username) VALUES (?)", ("QZ",))

# Add to Movies Table
c.execute("INSERT INTO Movies (title, release_year, genre) VALUES (?, ?, ?)", ("Hacksaw Ridge", 2016, "War / Drama"))
c.execute("INSERT INTO Movies (title, release_year, genre) VALUES (?, ?, ?)", ("Predator Badlands", 2025, "Sci-Fi / Horror"))
c.execute("INSERT INTO Movies (title, release_year, genre) VALUES (?, ?, ?)", ("Five Nights at Freddy's", 2023, "Horror / Mystery"))

# Add to Ratings Table
c.execute("INSERT INTO Ratings (user_id, movie_id, rating) VALUES (?, ?, ?)", (1, 1, 9))
c.execute("INSERT INTO Ratings (user_id, movie_id, rating) VALUES (?, ?, ?)", (2, 1, 9))
c.execute("INSERT INTO Ratings (user_id, movie_id, rating) VALUES (?, ?, ?)", (3, 1, 8))
c.execute("INSERT INTO Ratings (user_id, movie_id, rating) VALUES (?, ?, ?)", (1, 2, 4))
c.execute("INSERT INTO Ratings (user_id, movie_id, rating) VALUES (?, ?, ?)", (2, 2, 6))
c.execute("INSERT INTO Ratings (user_id, movie_id, rating) VALUES (?, ?, ?)", (3, 2, 1))
c.execute("INSERT INTO Ratings (user_id, movie_id, rating) VALUES (?, ?, ?)", (1, 3, 5))
c.execute("INSERT INTO Ratings (user_id, movie_id, rating) VALUES (?, ?, ?)", (2, 3, 3))
c.execute("INSERT INTO Ratings (user_id, movie_id, rating) VALUES (?, ?, ?)", (3, 3, 6))

#Demonstrate data is now in our database
# Print all users
c.execute("SELECT * FROM Users")
rows = c.fetchall()
for row in rows:
    print(row)

# Print all movies
c.execute("SELECT * FROM Movies")
for row in c.fetchall():
    print(row)

# Print all Ratings
c.execute("SELECT * FROM Ratings")
for row in c.fetchall():
    print(row)

# Modify data / Update the first rating ID (Phoenix for Hacksaw Ridge to a 10 up from a nine)
c.execute("UPDATE Ratings SET rating = ? WHERE rating_id = ?", (10, 1))

print("\n Updated Ratings")

# Show update
c.execute("SELECT * FROM Ratings WHERE rating_id = ?", (1,))
user = c.fetchone()
print(user) 

print("\n")

# Delete data / Delete the QZ Rating for FNAF
c.execute("DELETE FROM Ratings WHERE rating_id = ?", (9,))

# Show update
c.execute("SELECT * FROM Ratings")
for row in c.fetchall():
    print(row)

print("\n")

# Find average rating for each movie in database
query = """
SELECT Movies.title, AVG(Ratings.rating) AS avg_rating
FROM Ratings
JOIN Movies ON Ratings.movie_id = Movies.movie_id
GROUP BY Movies.title"""

# Print Results
for row in c.execute(query):
    print(f"{row[0]} — Average Rating: {row[1]:.2f}")
 
# Commit and Close (Save and Exit)
conn.commit()
conn.close()
