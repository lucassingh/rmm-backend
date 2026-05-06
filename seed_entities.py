"""
Seed script: carga las categorías y entidades iniciales en la base de datos.
Las imágenes quedan en NULL — subirlas luego desde el backoffice.

Uso:
    python seed_entities.py
"""
from app.database import SessionLocal, engine
from app.models.user import User  # noqa: necesario para resolver el relationship de News
from app.models.news import News  # noqa: necesario para crear_all
from app.models.entity import EntityCategory, Entity
from app.database import Base

Base.metadata.create_all(bind=engine)

SEED_DATA = [
    {
        "name": "Agencias Enviadoras",
        "entities": [
            {
                "name": "Agencia Misionera Internacional",
                "web_url": None,
                "facebook_url": "https://www.facebook.com/www.AMI.digital",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491161954415",
                "is_white": False,
            },
            {
                "name": "Fronteras",
                "web_url": "https://fronterasiberoamerica.org/",
                "facebook_url": "https://www.facebook.com/arg.fronteras",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491169513596",
                "is_white": False,
            },
            {
                "name": "Jóvenes con una Misión",
                "web_url": "https://ywam.org/quienes-somos?lang=es",
                "facebook_url": "https://www.facebook.com/JucumYwamItuzaingo/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5493755214956",
                "is_white": False,
            },
            {
                "name": "Operación Movilización",
                "web_url": "http://www.om.org/",
                "facebook_url": "https://web.facebook.com/argentina.om/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491166836710",
                "is_white": True,
            },
            {
                "name": "Pueblos en Misión Internacional",
                "web_url": "https://pminternacional.org",
                "facebook_url": "https://web.facebook.com/pminternacional",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491151229265",
                "is_white": False,
            },
            {
                "name": "Latinlink",
                "web_url": "https://www.latinlink.org/int",
                "facebook_url": "https://www.facebook.com/latinlinkpage/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5493874201200",
                "is_white": False,
            },
            {
                "name": "Preciosa Sangre",
                "web_url": "http://www.preciosasangre.org/",
                "facebook_url": None,
                "whatsapp_url": "https://api.whatsapp.com/send?phone=54962770714",
                "is_white": False,
            },
            {
                "name": "Letra Argentina",
                "web_url": "https://letraargentina.wixsite.com/letra",
                "facebook_url": "https://www.facebook.com/letraargentina/",
                "whatsapp_url": None,
                "is_white": False,
            },
        ],
    },
    {
        "name": "Agencias de Envío Denominacionales",
        "entities": [
            {
                "name": "DNM - Unión de las Asambleas de Dios",
                "web_url": "https://dnmargentina.org/page/",
                "facebook_url": None,
                "whatsapp_url": None,
                "is_white": True,
            },
        ],
    },
    {
        "name": "Entidades de Capacitación",
        "entities": [
            {
                "name": "Centro de Capacitación Misionera Transcultural (CCMT)",
                "web_url": "https://ccmt.com.ar/",
                "facebook_url": "https://www.facebook.com/CCMTCentro/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5493537657147",
                "is_white": False,
            },
            {
                "name": "CECABIM",
                "web_url": "https://www.facebook.com/cecabim",
                "facebook_url": "https://www.facebook.com/cecabim",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5493814565415",
                "is_white": False,
            },
            {
                "name": "Centro Misionero",
                "web_url": "https://centromisionero.net/",
                "facebook_url": "https://www.facebook.com/centromisionerooficial",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491159369297",
                "is_white": False,
            },
            {
                "name": "Escuela de Misiones y Plantación de Iglesias (EMPI)",
                "web_url": "https://www.empi.com.ar/",
                "facebook_url": None,
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5493513503784",
                "is_white": False,
            },
            {
                "name": "Instituto Bíblico Río de la Plata (IBRP)",
                "web_url": "https://ibrp.com.ar/",
                "facebook_url": "https://www.facebook.com/IBRPoficial/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491137730665",
                "is_white": True,
            },
            {
                "name": "Manarah Latino",
                "web_url": None,
                "facebook_url": None,
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491166800142",
                "is_white": False,
            },
            {
                "name": "Programa de Capacitación Misionera Básica (PCMB)",
                "web_url": "http://pcmb.com.ar/",
                "facebook_url": None,
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491159794129",
                "is_white": False,
            },
            {
                "name": "Perspectivas Argentina",
                "web_url": "https://perspectivas.ar/",
                "facebook_url": "https://www.facebook.com/perspectivasargentina/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491154110092",
                "is_white": False,
            },
            {
                "name": "Semilla de Trigo",
                "web_url": None,
                "facebook_url": None,
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5492215574775",
                "is_white": False,
            },
        ],
    },
    {
        "name": "Iglesias Enviadoras",
        "entities": [
            {
                "name": "Iglesia de la Puerta Abierta",
                "web_url": "https://www.lapuertaabierta.org/",
                "facebook_url": "https://www.facebook.com/lapuertaabierta",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491132119184",
                "is_white": False,
            },
        ],
    },
    {
        "name": "Entidades de Movilización",
        "entities": [
            {
                "name": "Casa Misionera Rosario",
                "web_url": "https://www.lapuertaabierta.org/",
                "facebook_url": "https://www.facebook.com/CasaMisioneraRosario/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5493416429724",
                "is_white": False,
            },
            {
                "name": "Conexión Oriental",
                "web_url": "http://cnxoriental.com/",
                "facebook_url": "https://www.facebook.com/cnxoriental/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491131658062",
                "is_white": False,
            },
            {
                "name": "Cruzada Estudiantil y Profesional para Cristo (CRU)",
                "web_url": "https://www.cru.org/ar/es.html",
                "facebook_url": "https://www.facebook.com/CruzadaEstudiantil.Argentina/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5493426391047",
                "is_white": False,
            },
            {
                "name": "Iglesias en Misión",
                "web_url": "https://iglesiasenmision.org/",
                "facebook_url": "https://www.facebook.com/iglesiasenmision",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5491159369297",
                "is_white": False,
            },
            {
                "name": "Movida",
                "web_url": "https://www.movida-net.com/",
                "facebook_url": "https://www.facebook.com/cimaargentina/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5493516321025",
                "is_white": False,
            },
            {
                "name": "Negocios en la Extensión del Reino (NER)",
                "web_url": None,
                "facebook_url": "https://www.facebook.com/",
                "whatsapp_url": "https://api.whatsapp.com/send?phone=5492615006442",
                "is_white": False,
            },
            {
                "name": "Red Argentina de Iglesias y Ministerios (RAIM)",
                "web_url": "https://ministerioraim.weebly.com/",
                "facebook_url": "https://www.facebook.com/ministerio.raim.3",
                "whatsapp_url": None,
                "is_white": False,
            },
            {
                "name": "Parlamento y Fe Internacional",
                "web_url": "https://www.instagram.com/parlamentoyfe",
                "facebook_url": "https://www.facebook.com/share/16uVxzx9yf/",
                "whatsapp_url": "https://wa.me/5493512404204",
                "is_white": False,
            },
            {
                "name": "Jornadas Misioneras",
                "web_url": "https://www.jornadasmisioneras.org/",
                "facebook_url": None,
                "whatsapp_url": None,
                "is_white": True,
            },
        ],
    },
]


def run_seed():
    db = SessionLocal()
    try:
        existing = db.query(EntityCategory).count()
        if existing > 0:
            print(f"⚠️  Ya existen {existing} categorías en la base de datos. Seed omitido.")
            print("    Para re-ejecutar, elimina las categorías existentes primero.")
            return

        total_categories = 0
        total_entities = 0

        for cat_data in SEED_DATA:
            category = EntityCategory(name=cat_data["name"])
            db.add(category)
            db.flush()

            for ent_data in cat_data["entities"]:
                entity = Entity(
                    name=ent_data["name"],
                    image_url=None,
                    web_url=ent_data.get("web_url"),
                    facebook_url=ent_data.get("facebook_url"),
                    whatsapp_url=ent_data.get("whatsapp_url"),
                    is_white=ent_data.get("is_white", False),
                    category_id=category.id,
                )
                db.add(entity)
                total_entities += 1

            total_categories += 1
            print(f"  ✓ Categoría '{cat_data['name']}' — {len(cat_data['entities'])} entidades")

        db.commit()
        print(f"\n✅ Seed completado: {total_categories} categorías, {total_entities} entidades.")
        print("   Las imágenes quedan en NULL — súbelas desde el backoffice.")

    except Exception as e:
        db.rollback()
        print(f"❌ Error durante el seed: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    run_seed()
