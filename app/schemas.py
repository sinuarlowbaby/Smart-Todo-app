
#------------------
# User Schema
#------------------

class UserBase(BaseModel):
    name: str
    email: str


class UserCreate(UserBase):
    password: str

class UserUpdate(UserBase):
    name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        orm_mode = True


#------------------
# Todo Schema
#------------------

class TodoBase(BaseModel):
    title: str
    description: str
    status: str
    priority: int
    id_deleted: bool
    due_date: datetime
