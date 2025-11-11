from .. import models,Shcemas, oauth2, utils
from fastapi import FastAPI, Body, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from ..database import get_db
from typing import Optional, List
from sqlalchemy import func

router = APIRouter(
    prefix="/posts",
    tags=['posts']
)

@router.get("/")
def get_posts(db: Session = Depends(get_db), limit: int = 10,Skip: int = 0, search: Optional[str] = ""):
    posts = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote,
                                     models.Post.id == models.Vote.post_id, isouter=True).group_by(
                                    models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(Skip).all()
    return [{"post": Shcemas.PostResponse.model_validate(post), "votes": votes} for post, votes in posts]
        
    

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Shcemas.PostResponse)
def create_posts(post: Shcemas.PostCreate, db: Session = Depends(get_db), 
                 current_user: int = Depends(oauth2.get_current_user)):
    new_post = models.Post(user_id = current_user.id,**post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    #cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING *""",
    #(post.title, post.content, post.published))
    #new_post = cursor.fetchone()
    #conn.commit()
    return new_post

@router.get("/{id}")
def get_posts(id : int, db: Session = Depends(get_db)):
    result = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
                    models.Vote, models.Post.id == models.Vote.post_id, isouter=True).group_by(
                                                models.Post.id).filter(models.Post.id == id).first()
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = f"post with id: {id} was not found")
    post,votes = result
    return {"post": Shcemas.PostResponse.model_validate(post), "votes": votes}
 
@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_posts(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)  
    #cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""",(str(id),))
    #deleted_post = cursor.fetchone()
    #conn.commit()
    if post_query.first() == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} does not exist")
    
    if post_query.first().user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="not authorized to perform requested action")
    
    post_query.delete(synchronize_session = False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}", response_model=Shcemas.PostResponse)
def update_post(id: int, post: Shcemas.PostCreate, db: Session = Depends(get_db)
    ,current_user: int = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    if post_query.first() == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} does not exist")
    
    if post_query.first().user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="not authorized to perform requested action")
    
    post_query.update(post.model_dump(), synchronize_session=False)
    db.commit()
    return post_query.first()