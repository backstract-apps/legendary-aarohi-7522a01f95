from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.put('/contacts/id/')
async def put_contacts_id(raw_data: schemas.PutContactsId, db: Session = Depends(get_db)):
    try:
        return await service.put_contacts_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/contacts/')
async def post_contacts(raw_data: schemas.PostContacts, db: Session = Depends(get_db)):
    try:
        return await service.post_contacts(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/contacts/id/')
async def delete_contacts_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_contacts_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/companies/')
async def get_companies(db: Session = Depends(get_db)):
    try:
        return await service.get_companies(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/')
async def get_interactions(db: Session = Depends(get_db)):
    try:
        return await service.get_interactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/contacts/')
async def get_contacts(db: Session = Depends(get_db)):
    try:
        return await service.get_contacts(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/companies/id/')
async def get_companies_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_companies_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/companies/')
async def post_companies(raw_data: schemas.PostCompanies, db: Session = Depends(get_db)):
    try:
        return await service.post_companies(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/companies/id/')
async def put_companies_id(raw_data: schemas.PutCompaniesId, db: Session = Depends(get_db)):
    try:
        return await service.put_companies_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/contacts/id/')
async def get_contacts_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_contacts_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/companies/id/')
async def delete_companies_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_companies_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/opportunities/')
async def get_opportunities(db: Session = Depends(get_db)):
    try:
        return await service.get_opportunities(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/opportunities/id/')
async def get_opportunities_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_opportunities_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/opportunities/')
async def post_opportunities(raw_data: schemas.PostOpportunities, db: Session = Depends(get_db)):
    try:
        return await service.post_opportunities(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/id/')
async def get_interactions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_interactions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/interactions/')
async def post_interactions(raw_data: schemas.PostInteractions, db: Session = Depends(get_db)):
    try:
        return await service.post_interactions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/interactions/id/')
async def put_interactions_id(raw_data: schemas.PutInteractionsId, db: Session = Depends(get_db)):
    try:
        return await service.put_interactions_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/interactions/id/')
async def delete_interactions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_interactions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/opportunities/id/')
async def put_opportunities_id(raw_data: schemas.PutOpportunitiesId, db: Session = Depends(get_db)):
    try:
        return await service.put_opportunities_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/opportunities/id/')
async def delete_opportunities_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_opportunities_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

