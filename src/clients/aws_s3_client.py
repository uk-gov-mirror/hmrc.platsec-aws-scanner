from typing import List

from botocore.client import BaseClient

from src.clients import boto_try
from src.data.aws_s3_types import Bucket, BucketEncryption, to_bucket, to_bucket_encryption


class AwsS3Client:
    def __init__(self, boto_s3: BaseClient):
        self._s3 = boto_s3

    def list_buckets(self) -> List[Bucket]:
        return [to_bucket(bucket) for bucket in self._s3.list_buckets()["Buckets"]]

    def get_bucket_encryption(self, bucket: str) -> BucketEncryption:
        return boto_try(
            lambda: to_bucket_encryption(self._s3.get_bucket_encryption(Bucket=bucket)),
            BucketEncryption,
            f"unable to fetch encryption config for bucket '{bucket}'",
        )
