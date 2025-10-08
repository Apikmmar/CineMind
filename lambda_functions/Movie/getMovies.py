import os
import boto3
import json
from dotenv import load_dotenv

load_dotenv()

MOVIE_DDB_TABLE_NAME = os.getenv("MOVIE_DDB_TABLE")
AWS_REGION = os.getenv("AWS_REGION")
DDB_RESOURCE = boto3.resource('dynamodb', region_name=AWS_REGION)
MOVIE_DDB_TABLE = DDB_RESOURCE.Table(MOVIE_DDB_TABLE_NAME)

def lambda_handler(event, context):
    try:
        response = MOVIE_DDB_TABLE.scan()
        movies = response.get('Items', [])
        
        return {
            "statusCode": 200,
            "body": json.dumps(movies)
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }