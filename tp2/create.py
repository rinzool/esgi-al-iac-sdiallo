import boto3
from botocore.exceptions import ClientError

REGION = "eu-west-3"
PROFILE = "esgi"
USERNAME = "SDiallo"
user_lower = USERNAME.lower()
file_name = "source_code/source_code_paris.zip"
object_name = "source_code.zip"
bucket_name = f"esgi-paris-al-m2-iac-{user_lower}-tp2"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")

try:
    print(f"Création du bucket '{bucket_name}' dans la région {REGION}...")
    s3.create_bucket(
        Bucket=bucket_name,
        CreateBucketConfiguration={
            "LocationConstraint": REGION
        }
    )
    print("Bucket créé avec succès !")

    print("Ajout des tags...")
    s3.put_bucket_tagging(
        Bucket=bucket_name,
        Tagging={
            "TagSet": [
                {"Key": "school", "Value": "esgi"},
                {"Key": "promotion", "Value": "al-m2"},
                {"Key": "user", "Value": user_lower}, 
            ]
        }
    )
    print("Tags ajoutés avec succès !")

    print(f"Upload de '{file_name}' vers '{bucket_name}'...")
    s3.upload_file(file_name, bucket_name, object_name)
    print("Fichier uploadé avec succès !")

except ClientError as e:
    print(f"Erreur AWS : {e}")
