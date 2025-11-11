from sqlalchemy.orm import Session
from ..database import get_db
from fastapi import FastAPI, Body, Response, status, HTTPException, Depends, APIRouter
from pydantic import EmailStr
from .. import Shcemas, models, oauth2
from ..utils import hash,verify
from fastapi.security.oauth2 import OAuth2PasswordRequestForm

router = APIRouter(
    prefix="/login",
    tags=['authentication']
)

@router.post("/", response_model=Shcemas.Token)
def login(user:  OAuth2PasswordRequestForm = Depends() ,db: Session = Depends(get_db)):
   tuser = db.query(models.User).filter(models.User.email == user.username).first()
   if not tuser:
      raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="invalid credentials")
   if not verify(user.password, tuser.password):
      raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="invalid credentials") 
   
   access_token = oauth2.create_access_token(data = {"user_id": tuser.id})
   
   return {"access_token": access_token, "token_type": "bearer"}

   
   
      
      