import boto3, os
from botocore.exceptions import NoCredentialsError

def upload_to_aws(local_file, s3_file, args={}):
    s3 = boto3.client('s3', 
        aws_access_key_id=os.getenv('S3_ACCESS_KEY'),
        aws_secret_access_key=os.getenv('S3_SECRET_KEY')
    )

    try:
        # s3.upload_file(local_file, os.getenv('S3_BUCKET'), s3_file, ExtraArgs={'ContentType': content_type})
        s3.upload_file(local_file, os.getenv('S3_BUCKET'), s3_file, ExtraArgs=args)
        print("Upload Successful")
        return True
    
    except FileNotFoundError:
        print("The file was not found")
        return False
    
    except NoCredentialsError:
        print("Credentials not available")
        return False

def delete_file_from_aws(file_name):
    s3 = boto3.client('s3', 
        aws_access_key_id=os.getenv('S3_ACCESS_KEY'),
        aws_secret_access_key=os.getenv('S3_SECRET_KEY')
    )
    response = s3.delete_object(Bucket=os.getenv('S3_BUCKET'), Key=file_name)
    print(response)
    return True