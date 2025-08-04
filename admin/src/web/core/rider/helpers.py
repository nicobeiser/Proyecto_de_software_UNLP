def parse_responsible_parties_data(params):
    """
    Parsea y organiza los datos de las partes responsables desde los parámetros del formulario.

    Agrupa los datos de las partes responsables por índice y los convierte en una lista de diccionarios.
    Luego, actualiza los parámetros originales con la lista de partes responsables.

    Args:
        params (dict): Los parámetros del formulario que contienen los datos de las partes responsables.

    Returns:
        dict: Los parámetros actualizados con la lista de partes responsables.
    """
    responsible_parties = []

    # Agrupar los valores por índice
    grouped_data = {}
    keys_to_remove = []

    index = 0
    field_name = ""
    for key, values in params.items():
        if key.startswith("responsible_parties"):
            index = int(key.split("[")[1].split("]")[0])
            field_name = key.split("[")[2].split("]")[0]
            if index not in grouped_data:
                grouped_data[index] = {}
            grouped_data[index][field_name] = values
            keys_to_remove.append(key)

    # Eliminar las claves después de la iteración
    for key in keys_to_remove:
        params.pop(key)

    # Convertir el diccionario en una lista de diccionarios
    responsible_parties = [grouped_data[index] for index in sorted(grouped_data)]

    params.update({"responsible_parties": responsible_parties})

    return params


def parse_riders_data(params):
    """
    Parsea y organiza los datos de las partes responsables desde los parámetros del formulario.

    Agrupa los datos de las partes responsables por índice y los convierte en una lista de diccionarios.
    Luego, actualiza los parámetros originales con la lista de partes responsables.

    Args:
        params (dict): Los parámetros del formulario que contienen los datos de las partes responsables.

    Returns:
        dict: Los parámetros actualizados con la lista de partes responsables.
    """
    params["age"] = int(params["age"])

    params["has_disability_certificate"] = params.get("disability_certificate") == "yes"
    if params["has_disability_certificate"]:
        if params["disability_name"] == "OTRO":
            params["disability_name"] = params.get("other_diagnosis")
            params.pop("other_diagnosis")
        else:
            params["disability_name"] = params.get("disability_name")
            params.pop("other_diagnosis")
    else:
        params["disability_name"] = None
        params["disability_type"] = None
        params.pop("other_diagnosis")

    params.pop("disability_certificate")

    if params["scholarship"] == "yes":
        params["has_scholarship"] = True
        params["scholarship_percentage"] = int(params["scholarship_percentage"])
    else:
        params["has_scholarship"] = False
        params["scholarship_percentage"] = None
    params.pop("scholarship")

    params["has_guardianship"] = params.get("has_guardianship") == "yes"

    if params["pension"] == "yes":
        params["has_pension"] = True
        params["pension_type"] = params.get("pension_type")
    else:
        params["has_pension"] = False
        params["pension_type"] = None
    params.pop("pension")

    return params
