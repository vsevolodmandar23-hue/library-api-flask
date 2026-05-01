from marshmallow import Schema, fields, validate


class BookCreateSchema(Schema):
    title = fields.String(required=True, validate=validate.Length(min=1, max=200))
    author = fields.String(required=True, validate=validate.Length(min=1, max=120))
    description = fields.String(required=True, validate=validate.Length(min=1, max=1000))
    status = fields.String(required=True, validate=validate.OneOf(["available", "borrowed"]))
    year = fields.Integer(required=True, validate=validate.Range(min=0, max=2100))


class BookResponseSchema(BookCreateSchema):
    id = fields.UUID(required=True)


book_create_schema = BookCreateSchema()
book_response_schema = BookResponseSchema()
books_response_schema = BookResponseSchema(many=True)
