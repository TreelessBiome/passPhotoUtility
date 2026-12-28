from dotenv import load_dotenv
import boto3, os, requests
from botocore.exceptions import *
from flask import *
load_dotenv()
from datetime import *
from zoneinfo import *



r2 = Blueprint('r2', __name__, template_folder="templates")


s3 = boto3.client(
    service_name='s3',
    # Provide your R2 endpoint: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
    endpoint_url= os.getenv("CLOUDFLARE_S3_API"),
    # Provide your R2 Access Key ID and Secret Access Key
    aws_access_key_id=os.getenv("CLOUDFLARE_TOKEN_ACCESS_KEY"),
    aws_secret_access_key=os.getenv("CLOUDFLARE_TOKEN_SECRET_KEY"),
    region_name='auto',  # Required by boto3, not used by R2
    
)

def expandedPresignedURL(method,upload_path):
    
    if (upload_path is None):
        return [False, "File name unavailable."]

    if method not in ["get_object", "put_object"]:
        return [False, "Improper HTTP Method."]

    try:
        response = s3.generate_presigned_url(
            method,
            Params = {"Bucket" : os.getenv("BUCKET_NAME"),
                      "Key" : upload_path}, 
            ExpiresIn = 3600,)
        
    except (ClientError, BotoCoreError, OSError) as e:
        return [False,"Upload Error:{e}"]
    return response


def put_r2(upload_path, file_path):
    if (upload_path is None):
            return [False, "File name unavailable."]
    presigned_url = expandedPresignedURL("put_object", upload_path)

    if isinstance(presigned_url, str):
        with open(file_path, "rb") as f:
            response = requests.put(presigned_url, data=f)

        response.raise_for_status()
        return[True, response.status_code]
    else:
        presigned_url.append("PUT")
        return presigned_url



def get_r2(upload_path):
    presigned_url = expandedPresignedURL("get_object", upload_path)

    if isinstance(presigned_url, str):
        return[True, presigned_url]
    else:
        presigned_url.append("GET")
        return presigned_url





