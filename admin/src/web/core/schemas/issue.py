from marshmallow import Schema, fields


class IssueSchema(Schema):
    title = fields.Str(required=True)
    email = fields.Email(required=True)  # preguntar, le pongo email o str?
    description = fields.Str(required=True)
    status = fields.Str(missing="created")
    created_at = fields.DateTime()
    closed_at = fields.DateTime()
