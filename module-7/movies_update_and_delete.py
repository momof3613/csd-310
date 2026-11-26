# Name: Ajanae Stanback
# Assignment: Module 7.2 - Movies: Update & Deletes
# Date: November 26, 2026
# Description: Insert, update, delete, and display movie records.

import mysql.connector
from dotenv import dotenv_values
from pathlib import Path

# Read database login information from .env
secrets = dotenv_values(
    Path(__file__).resolve().parent.parent / "module-5" / ".env"
)

config = {
    "user": secrets["USER"],
    "password": secrets["PASSWORD"],
    "host": secrets["HOST"],
    "database": secrets["DATABASE"],
    "raise_on_warnings": True
}


# Function to display films using INNER JOINs
def show_films(cursor, title):

    cursor.execute("""
        SELECT film_name AS Name,
               film_director AS Director,
               genre_name AS Genre,
               studio_name AS Studio
        FROM film
        INNER JOIN genre ON film.genre_id = genre.genre_id
        INNER JOIN studio ON film.studio_id = studio.studio_id
    """)

    films = cursor.fetchall()

    print("\n-- {} --".format(title))

    for film in films:
        print("Film Name: {}".format(film[0]))
        print("Director: {}".format(film[1]))
        print("Genre Name: {}".format(film[2]))
        print("Studio Name: {}\n".format(film[3]))


db = None
cursor = None

try:
    # Connect to the movies database
    db = mysql.connector.connect(**config)
    cursor = db.cursor()

    # Display original film records
    show_films(cursor, "DISPLAYING FILMS")

    # Insert Jurassic Park into the film table
    cursor.execute("""
        INSERT INTO film
        (film_name, film_releaseDate, film_runtime,
         film_director, studio_id, genre_id)
        SELECT %s, %s, %s, %s, %s, %s
        WHERE NOT EXISTS (
            SELECT 1 FROM film WHERE film_name = %s
        )
    """, ("Jurassic Park", "1993", 127,
          "Steven Spielberg", 3, 2, "Jurassic Park"))

    # Display films after inserting Jurassic Park
    show_films(cursor, "DISPLAYING FILMS AFTER INSERT")

    # Update Alien to the Horror genre
    cursor.execute("""
        UPDATE film
        SET genre_id = 1
        WHERE film_name = 'Alien'
    """)

    # Display films after updating Alien
    show_films(cursor,
               "DISPLAYING FILMS AFTER UPDATE- Changed Alien to Horror")

    # Delete Gladiator from the film table
    cursor.execute("""
        DELETE FROM film
        WHERE film_name = 'Gladiator'
    """)

    # Display films after deleting Gladiator
    show_films(cursor, "DISPLAYING FILMS AFTER DELETE")

    # Save database changes
    db.commit()

except mysql.connector.Error as err:
    print("Database error: {}".format(err))

    if db is not None:
        db.rollback()

finally:
    # Close the cursor and database connection
    if cursor is not None:
        cursor.close()

    if db is not None and db.is_connected():
        db.close()

