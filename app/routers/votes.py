from .. import models,Shcemas, oauth2
from fastapi import status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from ..database import get_db


router = APIRouter(
    prefix="/votes",
    tags=['votes']
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(vote: Shcemas.Vote, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):

    post_query = db.query(models.Post).filter(models.Post.id == vote.post_id)
    if not post_query.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {vote.post_id} does not exist")

    vote_query = db.query(models.Vote).filter(models.Vote.post_id == vote.post_id, models.Vote.user_id == current_user.id)
    
    if(vote.dir == 1):
       
       if vote_query.first():
           raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail=f"user with id {current_user.id} has already voted on this post")
       new_vote = models.Vote(post_id=vote.post_id, user_id=current_user.id)
       db.add(new_vote)
       db.commit()
       return {"message": "successfully added vote"}
    else:
        if not vote_query.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="vote does not exist")
        vote_query.delete(synchronize_session=False)
        db.commit()
        
        return {"message": "successfully deleted vote"}
