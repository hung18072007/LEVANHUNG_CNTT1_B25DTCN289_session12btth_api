from sqlalchemy.orm import Session
from models import Learning
from schemas import CreateDocumentRequest, UpdateDocumentRequest

def get_all_documents(db: Session):
    return db.query(Learning).all()

def create_document(db: Session, payload: CreateDocumentRequest):
    new_doc = Learning(
        title=payload.title,
        subject=payload.subject,
        document_type=payload.document_type,
        file_url=payload.file_url
    )
    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)
    return new_doc

def update_document_by_id(db: Session, document_id: int, payload: UpdateDocumentRequest):
    doc = db.query(Learning).filter(Learning.id == document_id).first()
    if not doc:
        return None
    doc.title = payload.title
    doc.subject = payload.subject
    doc.document_type = payload.document_type
    doc.file_url = payload.file_url
    db.commit()
    db.refresh(doc)
    return doc

def delete_document_by_id(db: Session, document_id: int):
    doc = db.query(Learning).filter(Learning.id == document_id).first()
    if not doc:
        return None
    db.delete(doc)
    db.commit()
    return doc