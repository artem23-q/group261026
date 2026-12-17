import os

import boto3

import settings

BUCKET_NAME = 'testing'

s3_client = boto3.client(
    service_name='s3',
    region_name=settings.AWS_REGION,
    endpoint_url=settings.AWS_ENDPOINT_URL_S3,
    aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
    aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
)

target_file = 'Artem_Dymytrov.html'

#CREATE
s3_client.upload_file('Artem_Dymytrov.html', BUCKET_NAME, target_file)

url = f"{settings.AWS_ENDPOINT_URL_S3}/{BUCKET_NAME}/{"Artem_Dymytrov.html"}"
print(url)

#READ

list_of_files = s3_client.list_objects_v2(Bucket=BUCKET_NAME)
print(list_of_files)

#a



