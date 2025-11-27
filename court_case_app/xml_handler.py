import xml.dom.minidom
from sqlalchemy.orm import Session
from . import models

def export_advocates_to_xml(db: Session):
    advocates = db.query(models.Advocate).all()
    doc = xml.dom.minidom.Document()
    root = doc.createElement('advocates')
    doc.appendChild(root)
    for advocate in advocates:
        record = doc.createElement('advocate')
        root.appendChild(record)
        id_elem = doc.createElement('id')
        id_elem.appendChild(doc.createTextNode(str(advocate.id)))
        record.appendChild(id_elem)
        name_elem = doc.createElement('name')
        name_elem.appendChild(doc.createTextNode(advocate.name))
        record.appendChild(name_elem)
        license_elem = doc.createElement('license_number')
        license_elem.appendChild(doc.createTextNode(advocate.license_number))
        record.appendChild(license_elem)
        spec_elem = doc.createElement('specialization')
        spec_elem.appendChild(doc.createTextNode(advocate.specialization or ''))
        record.appendChild(spec_elem)
    return doc.toprettyxml()

def import_advocates_from_xml(db: Session, xml_content: str):
    doc = xml.dom.minidom.parseString(xml_content)
    advocates = doc.getElementsByTagName('advocate')
    for adv in advocates:
        name = adv.getElementsByTagName('name')[0].childNodes[0].data
        license_number = adv.getElementsByTagName('license_number')[0].childNodes[0].data
        specialization = adv.getElementsByTagName('specialization')[0].childNodes[0].data if adv.getElementsByTagName('specialization') else None
        new_adv = models.Advocate(name=name, license_number=license_number, specialization=specialization)
        db.add(new_adv)
    db.commit()