from typing import List

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy import select
from schemas import PostCreate, PostOut, PostUpdate
from database import Base, get_db, engine
from models import Post


Base.metadata.create_all(bind=engine)

api_router = APIRouter(prefix='/api/posts')

@api_router.post('/', response_model=PostOut)
def create_post(post_in: PostCreate, db=Depends(get_db)):
    post = Post(**post_in.model_dump())

    db.add(post)
    db.commit()
    db.refresh(post)

    return post

@api_router.get('/', response_model=List[PostOut])
def get_posts(db=Depends(get_db)):
    stmt = select(Post)
    posts = db.scalars(stmt).all()

    return posts


@api_router.get('/{post_id}', response_model=PostOut)
def get_post(post_id: int, db=Depends(get_db)):
    stmt = select(Post).where(Post.id == post_id)
    post = db.scalar(stmt)

    if not post:
        raise HTTPException(status_code=404, detail="Post topilmadi")

    return post


@api_router.put('/{post_id}', response_model=PostOut)
def update_post(post_id: int, post_update: PostUpdate, db=Depends(get_db)):
    stmt = select(Post).where(Post.id == post_id)
    post = db.scalar(stmt)

    if not post:
        raise HTTPException(status_code=404, detail="Post topilmadi")

    for key, value in post_update.model_dump().items():
        setattr(post, key, value)

    db.commit()
    db.refresh(post)

    return post


@api_router.delete('/{post_id}')
def delete_post(post_id: int, db=Depends(get_db)):
    stmt = select(Post).where(Post.id == post_id)
    post = db.scalar(stmt)

    if not post:
        raise HTTPException(status_code=404, detail="Post topilmadi")

    db.delete(post)
    db.commit()

    return {"message": "Post o'chirildi"}