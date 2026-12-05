from pydantic import BaseModel


class SocialPosts(BaseModel):
    linkedin: str
    x: str
    instagram: str