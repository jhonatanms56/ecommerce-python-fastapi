import boto3
from botocore.exceptions import ClientError
from app.models.user import UserCreate, UserResponse

_LOCALSTACK_ENDPOINT = "http://localhost:4566"
_TABLE = "Usuarios"

_dynamodb = boto3.client(
    "dynamodb",
    endpoint_url=_LOCALSTACK_ENDPOINT,
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test",
)


def get_by_user_id(user_id: str) -> UserResponse:
    try:
        response = _dynamodb.get_item(
            TableName=_TABLE,
            Key={"UserId": {"S": user_id}},
        )
    except ClientError as e:
        raise RuntimeError(f"DynamoDB error: {e.response['Error']['Message']}")

    item = response.get("Item")
    if not item:
        raise FileNotFoundError(f"User '{user_id}' not found")

    return UserResponse.from_dynamo(item)


def create_user(user: UserCreate) -> UserResponse:
    try:
        _dynamodb.put_item(
            TableName=_TABLE,
            # ConditionExpression ensures we don't overwrite an existing user
            ConditionExpression="attribute_not_exists(UserId)",
            Item={
                "UserId": {"S": user.user_id},
                "Name": {"S": user.name},
                "Email": {"S": user.email},
            },
        )
    except ClientError as e:
        if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
            raise ValueError(f"User '{user.user_id}' already exists")
        raise RuntimeError(f"DynamoDB error: {e.response['Error']['Message']}")

    return UserResponse(user_id=user.user_id, name=user.name, email=user.email)
