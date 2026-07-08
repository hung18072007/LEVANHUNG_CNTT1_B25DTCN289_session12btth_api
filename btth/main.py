from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import engine, Base, get_db
from schemas import CreateDocumentRequest, UpdateDocumentRequest, DocumentResponse, CreateDocumentResponse, UpdateDocumentResponse
import document_service

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/documents", response_model=List[DocumentResponse])
def get_documents(db: Session = Depends(get_db)):
    return document_service.get_all_documents(db)

@app.post("/documents", response_model=CreateDocumentResponse, status_code=status.HTTP_201_CREATED)
def add_document(payload: CreateDocumentRequest, db: Session = Depends(get_db)):
    result = document_service.create_document(db, payload)
    return CreateDocumentResponse(message="Thêm tài liệu thành công", data=result)

@app.put("/documents/{document_id}", response_model=UpdateDocumentResponse)
def update_document(document_id: int, payload: UpdateDocumentRequest, db: Session = Depends(get_db)):
    result = document_service.update_document_by_id(db, document_id, payload)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy tài liệu để cập nhật"
        )
    return UpdateDocumentResponse(message="Cập nhật tài liệu thành công", data=[result])

@app.delete("/documents/{document_id}", response_model=CreateDocumentResponse)
def remove_document(document_id: int, db: Session = Depends(get_db)):
    result = document_service.delete_document_by_id(db, document_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy tài liệu để xóa"
        )
    return CreateDocumentResponse(message="Xóa tài liệu thành công", data=result)