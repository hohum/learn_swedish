"""Day 2. Put the models in object storage.

In a workbench with the connection attached:  python upload.py
From your own computer, first set the five AWS_ variables below to your connection's values.
"""
import os
from pathlib import Path

import boto3
from botocore.exceptions import ClientError

MODELS = Path(__file__).resolve().parent / "models"


def storage():
    """A client made from the connection's environment variables. No keys in the code."""
    # >>> Return boto3.client("s3", ...) with endpoint_url, aws_access_key_id, aws_secret_access_key and region_name
    # >>> from AWS_S3_ENDPOINT, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY and AWS_DEFAULT_REGION in os.environ.
    return boto3.client("s3", endpoint_url=os.environ["AWS_S3_ENDPOINT"], region_name=os.environ["AWS_DEFAULT_REGION"],
                        aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
                        aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"])
    # <<<


def upload() -> list[str]:
    s3, bucket = storage(), os.environ["AWS_S3_BUCKET"]
    try:
        s3.head_bucket(Bucket=bucket)
    except ClientError as error:
        if error.response["ResponseMetadata"]["HTTPStatusCode"] != 404:
            raise
        s3.create_bucket(Bucket=bucket)
    s3.upload_file(str(MODELS / "sklearn" / "model.joblib"), bucket, "buns/model.joblib")
    s3.upload_file(str(MODELS / "onnx" / "1" / "model.onnx"), bucket, "buns-onnx/1/model.onnx")
    return [item["Key"] for item in s3.list_objects_v2(Bucket=bucket).get("Contents", [])]


if __name__ == "__main__":
    print("\n".join(upload()))
