from src.web.core.schemas.article import articles_schema
from flask import Blueprint, jsonify
from flask import Response
from flask import request
from src.web.core import content as content_module
from src.web.core import auth
import json


bp = Blueprint("content_api", __name__, url_prefix="/api/articles")


@bp.get("/<int:page>")
def index(page):
    """
    Obtener artículos con paginación

    parámetros:
      - nombre: page
        en: path
        descripción: El número de página
        requerido: true
        esquema:
          tipo: integer
          formato: int64
      - nombre: per_page
        en: query
        descripción: El número de artículos por página
        requerido: false
        esquema:
          tipo: integer
          formato: int64
      - nombre: author
        en: query
        descripción: El nombre del autor
        requerido: false
        esquema:
          tipo: string
      - nombre: published_from
        en: query
        descripción: La fecha de publicación desde
        requerido: false
        esquema:
          tipo: string
      - nombre: published_to
        en: query
        descripción: La fecha de publicación hasta
        requerido: false
        esquema:
          tipo: string
    respuestas:
        200:
            descripción: Una lista de artículos
            contenido:
              application/json:
                esquema:
                  tipo: objeto
                  propiedades:
                    contents:
                      tipo: array
                      items:
                        tipo: objeto
    """
    per_page = request.args.get("per_page", 6, type=int)
    author_name = request.args.get("author", None, type=str)
    published_from = request.args.get("published_from", None, type=str)
    published_to = request.args.get("published_to", None, type=str)

    query_obj = content_module.get_contents_query()
    query_obj = query_obj.filter_by(state="Publicado")
    if author_name:
        author = auth.get_user_by_alias(author_name)
        if author:
            query_obj = query_obj.filter_by(user_id=author.id)
        else:
            query_obj = query_obj.filter_by(user_id=None)
    elif published_from and published_to:
        if published_from > published_to:
            query_obj = query_obj.filter(False)
        else:
            query_obj = query_obj.filter(
                content_module.Content.published_at.between(
                    published_from, published_to
                )
            )
    elif published_from:
        query_obj = query_obj.filter(
            content_module.Content.published_at >= published_from
        )
    elif published_to:
        query_obj = query_obj.filter(
            content_module.Content.published_at <= published_to
        )

    pagination = query_obj.paginate(page=page, per_page=per_page)
    contents = pagination.items
    max_page = pagination.pages

    parsed_contents = []
    for content in contents:
        parsed_contents.append(
            {
                "author": content.user.name,
                "title": content.title,
                "content": content.body,
                "summary": content.pompadour,
                "published_at": content.published_at,
                "created_at": content.created_at,
                "updated_at": content.updated_at,
                "state": content.state,
            }
        )

    serialized_contents = articles_schema.dump(parsed_contents)

    response_data = {
        "contents": serialized_contents,
        "max_page": max_page,
    }

    content_json = json.dumps(response_data, ensure_ascii=False, default=str)

    return Response(content_json, mimetype="application/json", status=200)
