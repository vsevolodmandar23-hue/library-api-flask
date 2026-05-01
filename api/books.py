from flask import request
from flask_restful import Resource
from marshmallow import ValidationError

from repository.book_repository import BookRepository
from schemas.book import book_create_schema, book_response_schema, books_response_schema
from services.book_service import BookService

service = BookService(BookRepository())


class BookListResource(Resource):
    def get(self):
        """
        Get all books
        ---
        tags:
          - Books
        parameters:
          - name: status
            in: query
            type: string
            enum: [available, borrowed]
            required: false
          - name: author
            in: query
            type: string
            required: false
          - name: sort_by
            in: query
            type: string
            enum: [title, year]
            required: false
        responses:
          200:
            description: List of books
        """
        status = request.args.get("status")
        author = request.args.get("author")
        sort_by = request.args.get("sort_by")
        books = service.get_books(status=status, author=author, sort_by=sort_by)
        return books_response_schema.dump(books), 200

    def post(self):
        """
        Create a new book
        ---
        tags:
          - Books
        parameters:
          - in: body
            name: body
            required: true
            schema:
              type: object
              required: [title, author, description, status, year]
              properties:
                title:
                  type: string
                  example: Clean Code
                author:
                  type: string
                  example: Robert C. Martin
                description:
                  type: string
                  example: A handbook of agile software craftsmanship
                status:
                  type: string
                  enum: [available, borrowed]
                year:
                  type: integer
                  example: 2008
        responses:
          201:
            description: Book created
          400:
            description: Validation error
        """
        try:
            data = book_create_schema.load(request.get_json() or {})
        except ValidationError as error:
            return {"errors": error.messages}, 400

        book = service.create_book(data)
        return book_response_schema.dump(book), 201


class BookResource(Resource):
    def get(self, book_id):
        """
        Get book by ID
        ---
        tags:
          - Books
        parameters:
          - name: book_id
            in: path
            type: string
            required: true
        responses:
          200:
            description: Book found
          404:
            description: Book not found
        """
        book = service.get_book(book_id)
        if not book:
            return {"message": "Book not found"}, 404
        return book_response_schema.dump(book), 200

    def delete(self, book_id):
        """
        Delete book by ID. This endpoint is idempotent.
        ---
        tags:
          - Books
        parameters:
          - name: book_id
            in: path
            type: string
            required: true
        responses:
          204:
            description: Book deleted or already absent
        """
        service.delete_book(book_id)
        return "", 204
