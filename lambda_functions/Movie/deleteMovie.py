import os
import uuid
import boto3
import json
from dotenv import load_dotenv

load_dotenv()

MOVIE_DDB_TABLE_NAME = os.getenv("MOVIE_DDB_TABLE")
REVIEW_DDB_TABLE_NAME = os.getenv("REVIEW_DDB_TABLE")
AWS_REGION = os.getenv("AWS_REGION")
DDB_RESOURCE = boto3.resource('dynamodb', region_name=AWS_REGION)
MOVIE_DDB_TABLE = DDB_RESOURCE.Table(MOVIE_DDB_TABLE_NAME)
REVIEW_DDB_TABLE = DDB_RESOURCE.Table(REVIEW_DDB_TABLE_NAME)

def lambda_handler(event, context):
    try:
        arguments = event.get('arguments')
        
        movieId = arguments.get('movieId')
        
        if not movieId:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "movieId is required"})
            }
        
        reviews = REVIEW_DDB_TABLE.scan(
            FilterExpression=boto3.dynamodb.conditions.Attr('movie_id').eq(movieId)
        )
        
        for review in reviews['Items']:
            REVIEW_DDB_TABLE.delete_item(Key={'reviewId': review['reviewId']})
        
        MOVIE_DDB_TABLE.delete_item(Key={'movie_id': movieId})
        
        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Movie Successfully Deleted"})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
