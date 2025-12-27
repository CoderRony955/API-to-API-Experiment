from pydantic import BaseModel

class Url(BaseModel):
    url: str 

class POSTCreds(BaseModel):
    url: str
    data: dict