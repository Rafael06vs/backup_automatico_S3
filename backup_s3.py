import boto3, os
BUCKET_NAME = "meu-bucket-backup"
LOCAL_FOLDER = "./files"
def upload():
    s3 = boto3.client("s3")
    for root, dirs, files in os.walk(LOCAL_FOLDER):
        for f in files:
            path = os.path.join(root, f)
            s3.upload_file(path, BUCKET_NAME, f)
if __name__ == "__main__":
    upload()
