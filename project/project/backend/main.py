from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pydantic import field_validator
from sqlalchemy.orm import Session
import bcrypt
from datetime import datetime
from typing import Optional

from database import get_db, init_db
from models import User

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class RegisterRequest(BaseModel):
    username: str = Field(..., description="用户名")
    password: str = Field(..., description="密码")
    email: Optional[str] = Field(default=None, description="邮箱（可选）")
    
    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        print(f"Email validator called with: {v}, type: {type(v)}")
        if v is None or (isinstance(v, str) and v.strip() == ""):
            return None
        return v


class LoginRequest(BaseModel):
    username: str
    password: str


class ChatRequest(BaseModel):
    message: str


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/register")
def register(request: RegisterRequest, db: Session = Depends(get_db)):
    try:
        existing_user = db.query(User).filter(User.username == request.username).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="用户名已存在")

        if len(request.password) > 72:
            raise HTTPException(status_code=400, detail="密码长度不能超过 72 个字符")

        # 使用 bcrypt 哈希密码
        password_hash = bcrypt.hashpw(request.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        new_user = User(
            username=request.username,
            password_hash=password_hash,
            email=request.email
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {
            "message": "注册成功",
            "user_id": new_user.id,
            "username": new_user.username
        }
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        print("Error in register:", str(e))
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=f"注册失败: {str(e)}")


@app.post("/login")
def login(request: LoginRequest, db: Session = Depends(get_db)):
    try:
        user = db.query(User).filter(User.username == request.username).first()
        if not user:
            raise HTTPException(status_code=401, detail="用户名或密码错误")

        if not bcrypt.checkpw(request.password.encode('utf-8'), user.password_hash.encode('utf-8')):
            raise HTTPException(status_code=401, detail="用户名或密码错误")

        return {
            "message": "登录成功",
            "user_id": user.id,
            "username": user.username,
            "email": user.email
        }
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        print("Error in login:", str(e))
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=f"登录失败: {str(e)}")


@app.post("/chat")
async def chat(request: ChatRequest):
    message = request.message.strip()
    if not message:
        return {"reply": "请输入内容"}
    return {"reply": f"小落收到：{message}"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
