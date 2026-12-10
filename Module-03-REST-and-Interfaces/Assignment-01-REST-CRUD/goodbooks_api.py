#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov  2 13:37:49 2026

@author: manonkling
"""

from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

books = [
    {
        "id": 1,
        "title": "The Hunger Games",
        "author": "Suzanne Collins",
        "rating": 5
    },
    {
        "id": 2,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "rating": 4
    },
    {
        "id": 3,
        "title": "Devout",
        "author": "David Archuleta",
        "rating": 5
    },
    {
        "id": 4,
        "title": "In The Form of A Question",
        "author": "Amy Schneider",
        "rating": 4
    },
    {
    "id": 5,
        "title": "107 Days",
        "author": "Kamala Harris",
        "rating": 4.5
    }
     ]
@app.route('/goodbooks', methods=['GET'])
def get_goodbooks():
    return jsonify(books)

@app.route('/')
def home():
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Good Books Collection</title>
    </head>

    <body>
        <h1>My Good Books Collection</h1>
        <p>Welcome to my RESTful API book collection!</p>

        <h2>Book Ratings</h2>

        <div id="status">Loading books...</div>

        <table id="booksTable" border="1">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Title</th>
                    <th>Author</th>
                    <th>Rating</th>
                </tr>
            </thead>
            <tbody id="booksBody">
            </tbody>
        </table>
        <script>
    async function loadBooks() {
        const status = document.getElementById("status");
        const tableBody = document.getElementById("booksBody");

        // Display loading message
        status.textContent = "Loading books...";
        tableBody.innerHTML = "";

        try {
            // Retrieve JSON data from our Flask API
            const response = await fetch("/goodbooks");

            if (!response.ok) {
                throw new Error("Unable to retrieve books.");
            }

            const books = await response.json();

            // Create a new table row for each book
            books.forEach(book => {
                const row = document.createElement("tr");

                // Highlight books rated 4 or higher
                if (book.rating >= 4) {
                    row.style.backgroundColor = "#FFB6C1";
                }

                // Create table cells
                const idCell = document.createElement("td");
                idCell.textContent = book.id;

                const titleCell = document.createElement("td");
                titleCell.textContent = book.title;

                const authorCell = document.createElement("td");
                authorCell.textContent = book.author;

                const ratingCell = document.createElement("td");
                ratingCell.textContent = book.rating;

                // Add cells to the row
                row.appendChild(idCell);
                row.appendChild(titleCell);
                row.appendChild(authorCell);
                row.appendChild(ratingCell);

                // Add the row to the table
                tableBody.appendChild(row);
            });

            // Remove loading message
            status.textContent = "";

        } catch (error) {
            status.textContent = "Error loading books: " + error.message;
        }
    }

    // Load books when the webpage opens
    window.addEventListener("DOMContentLoaded", loadBooks);
</script>

    </body>
    </html>
    """

    return render_template_string(html)

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)
    