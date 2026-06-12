import boto3
from botocore.exceptions import ClientError

# LocalStack endpoint — swap for None (or remove endpoint_url) in real AWS
_LOCALSTACK_ENDPOINT = "http://localhost:4566"
_BUCKET = "ecommerce-bucket"

_s3_client = boto3.client(
    "s3",
    endpoint_url=_LOCALSTACK_ENDPOINT,
    region_name="us-east-1",
    # LocalStack doesn't need real credentials, but boto3 requires non-empty values
    aws_access_key_id="test",
    aws_secret_access_key="test",
)


def read_file(key: str) -> str:
    """Read a text file from S3 by key and return its contents as a string."""
    try:
        response = _s3_client.get_object(Bucket=_BUCKET, Key=key)
        return response["Body"].read().decode("utf-8")
    except ClientError as e:
        error_code = e.response["Error"]["Code"]
        if error_code == "NoSuchKey":
            raise FileNotFoundError(f"File '{key}' not found in bucket '{_BUCKET}'")
        raise
