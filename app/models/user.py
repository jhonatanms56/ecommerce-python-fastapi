from pydantic import BaseModel


class UserCreate(BaseModel):
    user_id: str
    name: str
    email: str


class UserResponse(BaseModel):
    user_id: str
    name: str
    email: str

    @classmethod
    def from_dynamo(cls, item: dict) -> "UserResponse":
        # DynamoDB returns values wrapped: {"S": "value"}, {"N": "123"}
        return cls(
            user_id=item["UserId"]["S"],
            name=item["Name"]["S"],
            email=item["Email"]["S"],
        )
