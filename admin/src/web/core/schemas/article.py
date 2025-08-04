from marshmallow import Schema, fields


class ArticleSchema(Schema):
    author = fields.Str(dump_only=True)
    title = fields.Str(dump_only=True)
    content = fields.Str(dump_only=True)
    published_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
    summary = fields.Str(dump_only=True)
    status = fields.Str(dump_only=True)


article_schema = ArticleSchema()
articles_schema = ArticleSchema(many=True)
