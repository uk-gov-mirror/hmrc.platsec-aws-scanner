from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Callable, Dict, Optional


@dataclass
class Bucket:
    name: str
    encryption: BucketEncryption


def to_bucket(bucket_dict: Dict[Any, Any]) -> Bucket:
    return Bucket(name=bucket_dict["Name"], encryption=BucketEncryption())


@dataclass
class BucketEncryption:
    enabled: bool = False
    type: Optional[str] = None


def to_bucket_encryption(encryption_dict: Dict[Any, Any]) -> BucketEncryption:
    sse_config = encryption_dict["ServerSideEncryptionConfiguration"]["Rules"][0]["ApplyServerSideEncryptionByDefault"]
    algorithm = sse_config.get("SSEAlgorithm")
    key_id = sse_config.get("KMSMasterKeyID")

    algo_mapping: Dict[str, Callable[[], BucketEncryption]] = {
        "AES256": lambda: BucketEncryption(enabled=True, type="aes"),
        "aws:kms": lambda: BucketEncryption(enabled=True, type="aws" if "alias/aws/" in key_id else "cmk"),
    }

    return algo_mapping[algorithm]()
