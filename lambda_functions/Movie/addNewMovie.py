import os
import uuid
import boto3
import json
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

MOVIE_DDB_TABLE_NAME = os.getenv("MOVIE_DDB_TABLE")
AWS_REGION = os.getenv("AWS_REGION")
DDB_RESOURCE = boto3.resource('dynamodb', region_name=AWS_REGION)
MOVIE_DDB_TABLE = DDB_RESOURCE.Table(MOVIE_DDB_TABLE_NAME)

def lambda_handler(event, context):
    try:
        arguments = event.get('arguments')
        
        movieName = arguments.get('movieName')
        description = arguments.get('description')
        genre = arguments.get('genre')
        director = arguments.get('director')
        releaseDate = arguments.get('releaseDate')
        
        movieId = str(uuid.uuid4())
        now = datetime.now().strftime('%Y-%m-%dT%H:%M:%S.%fZ')
        
        payload = {
            'movie_id': movieId,
            'movieName': movieName,
            'description': description,
            'genre': genre,
            'director': director,
            'releaseDate': releaseDate,
            'createdAt': now,
            'updatedAt': now,
        }
        
        MOVIE_DDB_TABLE.put_item(Item=payload)
        
        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Movie Successfully Created"})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
