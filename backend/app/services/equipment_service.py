from app.common.exceptions import BusinessException
from app.common.response import PageResponse
from app.models.lab import Lab
from app.models.equipment import Equipment
from app.schemas.equipment import (
    EquipmentCreateRequest,
    EquipmentResponse,
    EquipmentUpdateRequest,
)
from sqlalchemy.orm import Session
from operator import or_


def get_equipment_page_list(
    db: Session,
    page: int,
    page_size: int,
    keywords: str | None = None,
    lab_id: int | None = None,
):

    query = db.query(Equipment)
    if lab_id:
        query = query.filter(Equipment.lab_id == lab_id)
    if keywords:
        query = query.filter(Equipment.name.ilike(f"%{keywords}%"))
    total = query.count()
    items = (
        query.order_by(Equipment.id.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    result = []
    for item in items:
        res = EquipmentResponse.model_validate(item)
        res.lab_name = item.lab.name if item.lab else None
        result.append(res)

    return PageResponse(list=result, total=total)


def create_equipment(db: Session, data: EquipmentCreateRequest):
    """Create new equipment"""
    exist = db.query(Equipment).filter(Equipment.name == data.name).first()
    if exist:
        raise BusinessException(message="Equipment already exists.")

    equipment = Equipment(**data.model_dump(exclude_none=True))
    db.add(equipment)
    db.commit()
    db.refresh(equipment)

    res = EquipmentResponse.model_validate(equipment)
    res.lab_name = equipment.lab.name if equipment.lab else None

    return res


def update_equipment(db: Session, equipment_id: int, data: EquipmentUpdateRequest):

    # == equipment need to exist when updating ==
    equipment = db.query(Equipment).filter(Equipment.id == equipment_id).first()
    if not equipment:
        raise BusinessException(message="Equipment does not exist.")

    payload = data.model_dump(exclude_none=True)

    # == Updated lab need to exist ==
    lab_id = payload.get("lab_id", equipment.lab_id)
    lab = db.query(Lab).filter(Lab.id == lab_id).first()
    if not lab:
        raise BusinessException(message="Lab does not exist.")

    # == Same lab cannot have equipment with same name ==
    name = payload.get("name", equipment.name)
    exist = db.query(Equipment).filter(
        Equipment.lab_id == lab_id, Equipment.name == name, Equipment.id != equipment.id
    )
    if exist:
        raise BusinessException(
            message="Same lab cannot have two equipments with same name."
        )

    for filed, value in payload.items():
        setattr(equipment, filed, value)

    db.commit()
    db.refresh(equipment)

    res = EquipmentResponse.model_validate(equipment)
    res.lab_name = equipment.lab.name if equipment.lab else None

    return EquipmentResponse.model_validate(equipment)


def delete_equipment(db: Session, equipment_id: int):

    equipment = db.query(Equipment).filter(Equipment.id == equipment_id).first()
    if not equipment:
        raise BusinessException(message="Equipment does not exists.")

    db.delete(equipment)
    db.commit()
