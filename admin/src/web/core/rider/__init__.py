from src.web.core.database import db
from src.web.core.rider.rider import Rider
from src.web.core.rider.rider import Document
from src.web.core.rider.rider import ResponsibleParty
from flask import current_app
import ulid
from sqlalchemy.types import String
from sqlalchemy import cast

def get_all():
    """
    Obtiene todos los jinetes/amazonas.
    Returns:
        list: jinetes/amazonas.
    """
    return Rider.query.filter_by(active=True).all()

def  list_riders(limit,page, query=None, search_method=None, order_method=None):
    """
    Se obtienen todos los jinetes/amazonas.
    Args:
        limit (int): cantidad de jinetes/amazonas a obtener.
        query (str): término de búsqueda.
        search_method (str): campo por el cual buscar.
        order_method (str): campo por el cual ordenar.
    Returns:
        list: jinetes/amazonas.
    """
    riders_query = Rider.query.filter_by(active=True)

    if query and search_method:
        if search_method == "first_name":
            riders_query = riders_query.filter(Rider.first_name.ilike(f"%{query}%"))
        elif search_method == "last_name":
            riders_query = riders_query.filter(Rider.last_name.ilike(f"%{query}%"))
        elif search_method == "id":
            riders_query = riders_query.filter(cast(Rider.id, String).ilike(f"%{query}%"))
        elif search_method == "proffesionals_in_charge":
            riders_query = riders_query.filter(
                Rider.proffesionals_in_charge.ilike(f"%{query}%")
            )

    if order_method:
        if order_method == "first_name_asc":
            riders_query = riders_query.order_by(Rider.first_name.asc())
        elif order_method == "first_name_desc":
            riders_query = riders_query.order_by(Rider.first_name.desc())
        elif order_method == "last_name_asc":
            riders_query = riders_query.order_by(Rider.last_name.asc())
        elif order_method == "last_name_desc":
            riders_query = riders_query.order_by(Rider.last_name.desc())

    return riders_query.paginate(page=page,per_page=limit)


def create_rider(**kwargs):
    """Se crea un jinete/amazona.
    Args:
        **kwargs: datos del jinete/amazona.
    Returns:
        Rider: jinete/amazona creado.
    """
    # Obtener los datos de responsible_parties de kwargs
    responsible_parties_data = kwargs.pop("responsible_parties", [])

    # Crear el jinete/amazona
    rider = Rider(**kwargs)
    db.session.add(rider)
    db.session.commit()  # Necesitamos commit para obtener el id del rider

    # Crear instancias de ResponsibleParty y asignarles el rider_id
    for party_data in responsible_parties_data:
        create_responsible_party(**party_data, rider_id=rider.id)

    db.session.commit()
    return rider


def get_rider_by_id(rider_id):
    """Se obtiene un jinete/amazona por su id.
    Args:
        rider_id (int): id del jinete/amazona.
    Returns:
        Rider: jinete/amazona.
    """
    rider = Rider.query.get(rider_id)
    if rider and rider.active:
        return rider
    else:
        return None

def get_riders_with_scholarship():
    """
    Obtiene los jinetes/amazonas con beca.
    Returns:
        list: jinetes/amazonas.
    """
    return Rider.query.filter(Rider.has_scholarship == True, Rider.active == True).all()

def get_riders_with_scholarship_limited():
    """
    Obtiene los jinetes/amazonas con beca.
    Returns:
        list: jinetes/amazonas.
    """
    return Rider.query.filter(Rider.has_scholarship == True, Rider.active == True).limit(10).all()


def update_rider(rider_id, **kwargs):
    """Se actualiza un jinete/amazona.
    Args:
        rider_id (int): id del jinete/amazona.
        **kwargs: datos a actualizar.
    Returns:
        Rider: jinete/amazona actualizado.
    """
    rider = get_rider_by_id(rider_id)



    current_responsible_parties = get_responsible_parties_by_rider_id(rider_id)

    for key, value in kwargs.items():
        if key == "responsible_parties":
            # Actualizar partes responsables
            for party_data in value:
                party_id = party_data.pop("id", None)
                if party_id:
                    update_responsible_party(party_id, **party_data)
                else:
                    party_data["rider_id"] = rider_id
                    create_responsible_party(**party_data)
                if party_id in [party.id for party in current_responsible_parties]:
                    current_responsible_parties = [
                        party
                        for party in current_responsible_parties
                        if party.id != party_id
                    ]
        else:
            setattr(rider, key, value)


    # Eliminar partes responsables que desaparecieron
    for party in current_responsible_parties:
        delete_responsible_party(party_id=party.id)

    db.session.commit()
    return rider


def delete_rider(rider_id):
    """
    Se elimina un jinete/amazona.
    Args:
        rider_id (int): id del jinete/amazona.
    Returns:
        Rider: jinete/amazona eliminado.
    """
    rider = get_rider_by_id(rider_id)
    rider.active = False
    db.session.commit()
    return rider


def get_responsible_parties_by_rider_id(rider_id):
    """Se obtienen los responsables de un jinete/amazona.
    Args:
        rider_id (int): id del jinete/amazona.
    Returns:
        list: responsables.
    """
    return ResponsibleParty.query.filter_by(rider_id=rider_id).all()


def update_responsible_party(party_id, **kwargs):
    """Se actualiza un responsable.
    Args:
        party_id (int): id del responsable.
        **kwargs: datos a actualizar.
    Returns:
        ResponsibleParty: responsable actualizado.
    """
    party = ResponsibleParty.query.get(party_id)
    for key, value in kwargs.items():
        setattr(party, key, value)
    db.session.commit()
    return party


def create_responsible_party(**kwargs):
    """Se crea un responsable.
    Args:
        **kwargs: datos del responsable.
    Returns:
        ResponsibleParty: responsable creado.
    """
    party = ResponsibleParty(**kwargs)
    db.session.add(party)
    db.session.commit()
    return party


def delete_responsible_party(party_id):
    """
    Se elimina un responsable.
    Args:
        party_id (int): id del responsable.
    Returns:
        ResponsibleParty: responsable eliminado.
    """
    party = ResponsibleParty.query.get(party_id)
    if party:
        db.session.delete(party)
        db.session.commit()
    return party


def register_job_proposal(
    rider_id,
    work_proposal,
    condition,
    location,
    days,
    teacher_id,
    horse_conductor_id,
    horse_id,
    assistant_id,
):
    """
    Registra una propuesta de trabajo para un jinete/amazona.
    Args:
        rider_id (int): id del jinete/amazona.
        work_proposal (str): propuesta de trabajo.
        condition (str): condición del trabajo.
        location (str): ubicación del trabajo.
        days (list): días de trabajo.
        teacher_id (int): id del profesor.
        horse_conductor_id (int): id del conductor del caballo.
        horse_id (int): id del caballo.
        assistant_id (int): id del asistente.
    """

    rider = Rider.query.get(rider_id)
    print(
        f"recibo: {rider_id}, {work_proposal}, {condition}, {location}, {days}, {teacher_id}, {horse_conductor_id}, {horse_id}, {assistant_id}"
    )
    print(f"rider_antes: {rider}")
    rider.job_proposal = work_proposal
    rider.job_condition = condition
    rider.job_branch = location
    rider.job_days = days
    rider.job_tutor_id = teacher_id
    rider.job_horse_rider_id = horse_conductor_id
    rider.job_horse_id = horse_id
    rider.job_track_assistant_id = assistant_id
    print(f"rider_dsp: {rider}")
    db.session.commit()


def create_document(title, doc_type, format, source, rider_id):
    """
    Crea un nuevo documento.
    Args:
        title (str): título del documento.
        doc_type (str): tipo de documento.
        format (str): formato del documento (archivo o enlace).
        source (str): fuente del documento.
        rider_id (int): ID del jinete/amazona asociado.
    Returns:
        Document: documento creado.
    """
    if format == "file":
        # Subir archivo a MinIO
        client = current_app.storage.client
        bucket_name = "grupo39"

        file_id = str(ulid.new())
        file_name = f"{file_id}-{source.filename}"
        client.put_object(
            bucket_name,
            file_name,
            source,
            source.content_length,
            content_type=source.content_type,
        )
        source = file_name

    new_document = Document(
        title=title, type=doc_type, format=format, source=source, rider_id=rider_id
    )
    db.session.add(new_document)
    db.session.commit()
    return new_document


def get_document_by_id(document_id):
    """
    Obtiene un documento por su ID.
    Args:
        document_id (int): ID del documento.
    Returns:
        Document: documento.
    """
    return Document.query.get(document_id)


def get_documents_by_rider_id(
    rider_id, title=None, doc_type=None, order_by=None, page=1, limit=10
):
    """
    Obtiene documentos asociados a un jinete/amazona.
    Args:
        rider_id (int): ID del jinete/amazona.
        title (str): título del documento.
        doc_type (str): tipo de documento.
        order_by (str): criterio de ordenación.
        page (int): número de página.
        limit (int): cantidad de documentos por página.
    Returns:
        Pagination: documentos paginados.
    """
    query = Document.query.filter_by(rider_id=rider_id, active=True)

    if title:
        query = query.filter(Document.title.ilike(f"%{title}%"))

    if doc_type:
        query = query.filter_by(type=doc_type)

    if order_by:
        if order_by == "title_asc":
            query = query.order_by(Document.title.asc())
        elif order_by == "title_desc":
            query = query.order_by(Document.title.desc())
        elif order_by == "date_asc":
            query = query.order_by(Document.created_at.asc())
        elif order_by == "date_desc":
            query = query.order_by(Document.created_at.desc())

    return query.paginate(page=page, per_page=limit)


def edit_document(document_id, title, doc_type, format, source):
    """
    Edita un documento existente.
    Args:
        document_id (int): ID del documento.
        title (str): Nuevo título del documento.
        doc_type (str): Nuevo tipo del documento.
        format (str): Nuevo formato del documento.
        source (str): Nueva fuente del documento.
    Returns:
        Document: Documento actualizado.
    """
    document = get_document_by_id(document_id)
    if not document:
        raise ValueError("Documento no encontrado")

    document.title = title
    document.type = doc_type

    if format == "file":
        # Subir nuevo archivo a MinIO y actualizar la fuente
        client = current_app.storage.client
        bucket_name = "grupo39"

        # Eliminar el archivo anterior de MinIO
        if document.source:
            client.remove_object(bucket_name, document.source)

        # Subir el nuevo archivo a MinIO
        file_id = str(ulid.new())
        file_name = f"{file_id}-{source.filename}"
        client.put_object(
            bucket_name,
            file_name,
            source,
            source.content_length,
            content_type=source.content_type,
        )
        document.source = file_name
    else:
        document.source = source

    db.session.commit()
    return document


def delete_document(document_id):
    """
    Elimina un documento.
    Args:
        document_id (int): ID del documento.
    """
    document = Document.query.get(document_id)
    if document.format == "file":
        # Eliminar archivo de MinIO
        client = current_app.storage.client
        bucket_name = "grupo39"
        client.remove_object(bucket_name, document.source)
    db.session.delete(document)
    db.session.commit()
