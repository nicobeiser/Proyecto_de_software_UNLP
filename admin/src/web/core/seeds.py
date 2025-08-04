from datetime import date
from datetime import datetime
from src.web.core import auth
from src.web.core import ecuestre as Ecuestre
from src.web.core import rider
from src.web.core import issue
from src.web.core import rider_payment
from src.web.core import members
from src.web.core import payments
from src.web.core import content
from src.web.core import issue
from datetime import datetime, timedelta


def run():
    lucas = rider.create_rider(
        first_name="Lucas",
        last_name="Gómez",
        age=12,
        birth_date=date(2012, 5, 15),
        birth_location="La Plata",
        actual_residence_street="Calle 13",
        actual_residence_number="456",
        actual_residence_city="La Plata",
        actual_residence_province="Buenos Aires",
        phone_number="542219876543",
        emergency_contact_name="María Gómez",
        emergency_contact_phone="542219876544",
        has_scholarship=True,
        scholarship_percentage=50,
        has_disability_certificate=True,
        disability_name="Psicosis",
        disability_type="Motora",
        proffesionals_in_charge="Dra. Ana Martínez - Psiquiatra",
        familiar_allowance="Por Hijo con Discapacidad",
        has_pension=False,
        health_insurance_number="12345678",
        has_guardianship=True,
        scholar_institution_name="Escuela Especial Nro. 1",
        scholar_institution_address="Calle 14 nro 1234",
        scholar_institution_phone="4567890",
        scholar_institution_grade="3er grado",
        scholar_institution_observations="Adaptaciones curriculares",
        job_proposal="Hipoterapia",
        job_condition="Regular",
        job_branch="CASJ",
        job_days=["Lunes", "Miércoles", "Viernes"],
        active=True,
    )

    carmen = rider.create_rider(
        first_name="Carmen",
        last_name="Rodríguez",
        age=45,
        birth_date=date(1979, 9, 22),
        birth_location="Mar del Plata",
        actual_residence_street="Avenida Independencia",
        actual_residence_number="789",
        actual_residence_city="Mar del Plata",
        actual_residence_province="Buenos Aires",
        actual_residence_apartment="5A",
        phone_number="542236543210",
        emergency_contact_name="Roberto Rodríguez",
        emergency_contact_phone="542236543211",
        familiar_allowance="Ayuda escolar",
        has_scholarship=False,
        has_disability_certificate=True,
        disability_name="Esclerosis Múltiple",
        disability_type="Mental",
        proffesionals_in_charge="Dr. Carlos Sánchez - Neurólogo",
        has_pension=True,
        pension_type="Invalidez",
        health_insurance_number="87654321",
        has_guardianship=False,
        job_proposal="Monta terapéutica",
        job_condition="Regular",
        job_branch="HLP",
        job_days=["Martes", "Jueves"],
        active=True,
    )

    valentina = rider.create_rider(
        first_name="Valentina",
        last_name="López",
        age=16,
        birth_date=date(2008, 3, 10),
        birth_location="Rosario",
        actual_residence_street="Calle Mitre",
        actual_residence_number="234",
        actual_residence_apartment="3B",
        actual_residence_city="Rosario",
        actual_residence_province="Santa Fe",
        phone_number="543419876543",
        emergency_contact_name="Laura López",
        emergency_contact_phone="543419876544",
        has_scholarship=False,
        has_disability_certificate=False,
        has_pension=False,
        health_insurance_number="23456789",
        has_guardianship=False,
        scholar_institution_name="Escuela Secundaria Nro. 5",
        scholar_institution_address="Calle San Martín 567",
        scholar_institution_phone="3456789",
        scholar_institution_grade="4to año",
        job_proposal="Deporte ecuestre adaptado",
        job_condition="Regular",
        job_branch="OTRO",
        job_days=["Sábado"],
        active=True,
    )

    mateo = rider.create_rider(
        first_name="Mateo",
        last_name="Fernández",
        age=8,
        birth_date=date(2016, 11, 30),
        birth_location="Córdoba",
        actual_residence_street="Avenida Colón",
        actual_residence_number="1234",
        actual_residence_city="Córdoba",
        actual_residence_province="Córdoba",
        phone_number="543512345678",
        emergency_contact_name="Ana Fernández",
        emergency_contact_phone="543512345679",
        has_scholarship=True,
        scholarship_percentage=100,
        has_disability_certificate=True,
        disability_name="ECNE",
        disability_type="Visceral",
        proffesionals_in_charge="Dr. Juan Pérez - Neurólogo",
        familiar_allowance="Asignación Universal por Hijo",
        has_pension=False,
        health_insurance_number="34567890",
        has_guardianship=True,
        scholar_institution_name="Centro Educativo Terapéutico El Sol",
        scholar_institution_address="Av. San Martín 789",
        scholar_institution_phone="5678901",
        scholar_institution_grade="Nivel Inicial",
        job_proposal="Actividades recreativas",
        job_condition="De baja",
        job_branch="CASJ",
        job_days=["Miércoles"],
        active=True,
    )

    # se debe hashear la password y guardarla en la base de datos, no se debe
    # guardar la password en texto plano
    role_user_run()
    member_run()
    payment_run()
    content_run()
    # issues_run()
    print("Seeds ejecutadas con éxito")


def content_run():
    for i in range(1, 10):
        created_at = datetime.now() - timedelta(days=i)
        published_at = created_at - timedelta(days=1)

        content.create_content(
            title=f"Contenido {i}",
            body=f"Este es el contenido {i}",
            state="Publicado",
            pompadour=f"Copete del contenido {i}",
            published_at=published_at,
            user_id=1,
            user=auth.get_user_by_id(1),
        )


def role_user_run():
    fede = auth.create_user(
        email="fede@mail.com", password=auth.hashing_password("1234"), name="fede"
    )
    agus = auth.create_user(
        email="agus@mail.com", password=auth.hashing_password("1234"), name="agus"
    )
    miguel = auth.create_user(
        email="miguel@mail.com", password=auth.hashing_password("1234"), name="miguel"
    )
    fran = auth.create_user(
        email="fran@mail.com", password=auth.hashing_password("1234"), name="fran"
    )
    luca = auth.create_user(
        email="luca@mail.com", password=auth.hashing_password("1234"), name="luca"
    )
    valen = auth.create_user(
        email="valen@gmail.com", password=auth.hashing_password("1234"), name="valen"
    )

    editor = auth.create_role(name="Editor")
    admin = auth.create_role(name="Administrador")
    tecnic = auth.create_role(name="Tecnica")
    ecuestre = auth.create_role(name="Ecuestre")
    voluntariado = auth.create_role(name="Voluntariado")
    system_admin = auth.create_role(name="System Admin")

    user_index = auth.create_permission(name="user_index")
    user_new = auth.create_permission(name="user_new")
    user_destroy = auth.create_permission(name="user_destroy")
    user_update = auth.create_permission(name="user_update")
    user_show = auth.create_permission(name="user_show")

    ecuestre_show = auth.create_permission(name="ecuestre_show")
    ecuestre_index = auth.create_permission(name="ecuestre_index")
    ecuestre_new = auth.create_permission(name="ecuestre_new")
    ecuestre_destroy = auth.create_permission(name="ecuestre_destroy")
    ecuestre_update = auth.create_permission(name="ecuestre_update")

    paymentsm_index = auth.create_permission(name="payments_index")
    payments_show = auth.create_permission(name="payments_show")
    payments_new = auth.create_permission(name="payments_new")
    payments_destroy = auth.create_permission(name="payments_destroy")
    payments_update = auth.create_permission(name="payments_update")

    members_index = auth.create_permission(name="members_index")
    members_show = auth.create_permission(name="members_show")
    members_new = auth.create_permission(name="members_new")
    members_destroy = auth.create_permission(name="members_destroy")
    members_update = auth.create_permission(name="members_update")

    contact_index = auth.create_permission(name="contact_index")
    contact_show = auth.create_permission(name="contact_show")
    contact_new = auth.create_permission(name="contact_new")
    contact_destroy = auth.create_permission(name="contact_destroy")
    contact_update = auth.create_permission(name="contact_update")

    graphs_index = auth.create_permission(name="graphs_index")
    reports_index = auth.create_permission(name="reports_index")
    reports_show = auth.create_permission(name="reports_show")

    rider_new = auth.create_permission(name="rider_new")
    rider_index = auth.create_permission(name="rider_index")
    rider_show = auth.create_permission(name="rider_show")
    rider_destroy = auth.create_permission(name="rider_destroy")
    rider_update = auth.create_permission(name="rider_update")

    rider_payment_index = auth.create_permission(name="rider_payment_index")
    rider_payment_show = auth.create_permission(name="rider_payment_show")
    rider_payment_new = auth.create_permission(name="rider_payment_new")
    rider_payment_destroy = auth.create_permission(name="rider_payment_destroy")
    rider_payment_update = auth.create_permission(name="rider_payment_update")

    content_index = auth.create_permission(name="content_index")
    content_new = auth.create_permission(name="content_new")
    content_destroy = auth.create_permission(name="content_destroy")
    content_update = auth.create_permission(name="content_update")
    content_show = auth.create_permission(name="content_show")

    auth.assign_permission(admin, content_index)
    auth.assign_permission(admin, content_new)
    auth.assign_permission(admin, content_destroy)
    auth.assign_permission(admin, content_update)
    auth.assign_permission(admin, content_show)

    auth.assign_permission(editor, content_index)
    auth.assign_permission(editor, content_new)
    auth.assign_permission(editor, content_update)
    auth.assign_permission(editor, content_show)

    auth.assign_permission(system_admin, content_index)
    auth.assign_permission(system_admin, content_new)
    auth.assign_permission(system_admin, content_destroy)
    auth.assign_permission(system_admin, content_update)
    auth.assign_permission(system_admin, content_show)

    auth.assign_permission(admin, contact_index)
    auth.assign_permission(admin, contact_show)
    auth.assign_permission(admin, contact_new)
    auth.assign_permission(admin, contact_destroy)
    auth.assign_permission(admin, contact_update)

    auth.assign_permission(system_admin, contact_index)
    auth.assign_permission(system_admin, contact_show)
    auth.assign_permission(system_admin, contact_new)
    auth.assign_permission(system_admin, contact_destroy)
    auth.assign_permission(system_admin, contact_update)

    auth.assign_permission(admin, ecuestre_show)
    auth.assign_permission(admin, ecuestre_index)

    auth.assign_permission(system_admin, ecuestre_show)
    auth.assign_permission(system_admin, ecuestre_index)
    auth.assign_permission(system_admin, ecuestre_new)
    auth.assign_permission(system_admin, ecuestre_destroy)
    auth.assign_permission(system_admin, ecuestre_update)

    auth.assign_permission(tecnic, ecuestre_show)
    auth.assign_permission(tecnic, ecuestre_index)
    auth.assign_permission(ecuestre, ecuestre_show)
    auth.assign_permission(ecuestre, ecuestre_index)
    auth.assign_permission(ecuestre, ecuestre_new)
    auth.assign_permission(ecuestre, ecuestre_destroy)
    auth.assign_permission(ecuestre, ecuestre_update)

    auth.assign_permission(admin, user_index)
    auth.assign_permission(tecnic, user_new)
    auth.assign_permission(admin, user_destroy)
    auth.assign_permission(admin, user_update)
    auth.assign_permission(admin, user_show)
    auth.assign_permission(system_admin, user_index)
    auth.assign_permission(system_admin, user_new)
    auth.assign_permission(system_admin, user_destroy)
    auth.assign_permission(system_admin, user_update)
    auth.assign_permission(system_admin, user_show)

    auth.assign_permission(admin, members_index)
    auth.assign_permission(admin, members_show)
    auth.assign_permission(admin, members_new)
    auth.assign_permission(admin, members_destroy)
    auth.assign_permission(admin, members_update)
    auth.assign_permission(system_admin, members_index)
    auth.assign_permission(system_admin, members_show)
    auth.assign_permission(system_admin, members_new)
    auth.assign_permission(system_admin, members_destroy)
    auth.assign_permission(system_admin, members_update)

    auth.assign_permission(admin, graphs_index)
    auth.assign_permission(admin, reports_index)
    auth.assign_permission(admin, reports_show)
    auth.assign_permission(tecnic, graphs_index)
    auth.assign_permission(tecnic, reports_index)
    auth.assign_permission(tecnic, reports_show)

    auth.assign_permission(admin, paymentsm_index)
    auth.assign_permission(admin, payments_show)
    auth.assign_permission(admin, payments_new)
    auth.assign_permission(admin, payments_destroy)
    auth.assign_permission(admin, payments_update)
    auth.assign_permission(system_admin, paymentsm_index)
    auth.assign_permission(system_admin, payments_show)
    auth.assign_permission(system_admin, payments_new)
    auth.assign_permission(system_admin, payments_destroy)
    auth.assign_permission(system_admin, payments_update)

    auth.assign_permission(admin, rider_index)
    auth.assign_permission(admin, rider_new)
    auth.assign_permission(admin, rider_show)
    auth.assign_permission(admin, rider_destroy)
    auth.assign_permission(admin, rider_update)
    auth.assign_permission(tecnic, rider_index)
    auth.assign_permission(tecnic, rider_new)
    auth.assign_permission(tecnic, rider_show)
    auth.assign_permission(tecnic, rider_destroy)
    auth.assign_permission(tecnic, rider_update)
    auth.assign_permission(ecuestre, rider_index)
    auth.assign_permission(ecuestre, rider_show)

    auth.assign_permission(admin, rider_payment_index)
    auth.assign_permission(admin, rider_payment_show)
    auth.assign_permission(admin, rider_payment_new)
    auth.assign_permission(admin, rider_payment_destroy)
    auth.assign_permission(admin, rider_payment_update)
    auth.assign_permission(tecnic, rider_payment_index)
    auth.assign_permission(tecnic, rider_payment_show)

    auth.assign_role(fran, system_admin)
    auth.assign_role(fede, admin)
    auth.assign_role(agus, tecnic)
    auth.assign_role(agus, admin)
    auth.assign_role(miguel, ecuestre)
    auth.assign_role(fede, tecnic)
    auth.assign_role(luca, tecnic)
    auth.assign_role(valen, voluntariado)

    horse1 = Ecuestre.create_horse(
        name="Caballo1",
        birth_date=datetime.now(),
        gender="Macho",
        breed="Criollo",
        entry_date=datetime.now(),
    )
    horse2 = Ecuestre.create_horse(
        name="Caballo2",
        birth_date=datetime.now(),
        gender="Hembra",
        breed="Criollo",
        entry_date=datetime.now(),
    )

    print("Seeds roles ejecutadas con éxito")


def issues_run():
    for i in range(1, 30):
        issue.create_issue(
            name=f"Usuario x", email=f"email{i}@mail.com", message=f"Mensaje {i}"
        )


def member_run():

    job1 = members.create_job(description="Administrativo/a")
    profession1 = members.create_profession(description="Psicologo/a")

    job2 = members.create_job(description="Terapeuta")
    profession2 = members.create_profession(description="Psicomotricista")

    job3 = members.create_job(description="Conductor")
    profession3 = members.create_profession(description="Médico/a")

    job4 = members.create_job(description="Auxiliar de pista")
    profession4 = members.create_profession(description="Kinesiólogo/a")

    job5 = members.create_job(description="Herrero")
    profession5 = members.create_profession(description="Terapista Ocupacional")

    job6 = members.create_job(description="Veterinario")
    profession6 = members.create_profession(description="Psicopedagogo/a")

    job7 = members.create_job(description="Entrenador de Caballos")
    profession7 = members.create_profession(description="Docente")

    job8 = members.create_job(description="Domador")
    profession8 = members.create_profession(description="Profesor")

    job9 = members.create_job(description="Profesor de Equitación")
    profession9 = members.create_profession(description="Fonoaudiólogo/a")

    job10 = members.create_job(description="Docente de Capacitación")
    profession10 = members.create_profession(description="Veterinario/a")

    job11 = members.create_job(description="Auxiliar de mantenimiento")
    profession11 = members.create_profession(description="Otro")

    job12 = members.create_job(description="Otro")

    fede = members.create_member(
        name="franco",
        surname="mastantuono",
        dni=21000400,
        address="calle 7 y 50",
        email="franco@gmail.com",
        locality="gorina",
        phone_number="542219156789",
        start_date="2024-01-01",
        end_date=None,
        emergency_contact_name="Juan Suarez",
        emergency_contact_phone="542213245678",
        health_insurance="OSDE",
        health_insurance_number=16213,
        condicion="Activo",
        active=True,
        profession_id=profession1.id,
        job_id=job1.id,
    )
    members.assign_job(fede, job1)
    members.assign_profession(fede, profession1)


def payment_run():

    payment1_turco = payments.create_payment_in_db(
        amount=1000,
        date="2024-01-01",
        method="Proveedor",
        description="Pago de honorarios",
        beneficiary=None,
    )
    payment2_turco = payments.create_payment_in_db(
        amount=2000,
        date="2024-05-12",
        method="Gastos Varios",
        description="Pago de expensas",
        beneficiary=None,
    )
    print("Seeds de pagos ejecutadas con éxito")
