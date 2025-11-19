import os
import boto3
import json
from decimal import Decimal
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

REVIEW_DDB_TABLE_NAME = os.getenv("REVIEW_DDB_TABLE")
MOVIE_DDB_TABLE_NAME = os.getenv("MOVIE_DDB_TABLE")
AWS_REGION = os.getenv("AWS_REGION")
DDB_RESOURCE = boto3.resource('dynamodb', region_name=AWS_REGION)
REVIEW_DDB_TABLE = DDB_RESOURCE.Table(REVIEW_DDB_TABLE_NAME)
MOVIE_DDB_TABLE = DDB_RESOURCE.Table(MOVIE_DDB_TABLE_NAME)

def convert_decimal(obj):
    if isinstance(obj, list):
        return [convert_decimal(item) for item in obj]
    elif isinstance(obj, dict):
        return {key: convert_decimal(value) for key, value in obj.items()}
    elif isinstance(obj, Decimal):
        return float(obj)
    return obj

def lambda_handler(event, context):
    try:
        response = REVIEW_DDB_TABLE.scan()
        reviews = response.get('Items', [])
        
        for review in reviews:
            movie_id = review.get('movie_id')
            if movie_id:
                try:
                    movie_response = MOVIE_DDB_TABLE.get_item(Key={'movie_id': movie_id})
                    movie = movie_response.get('Item', {})
                    if movie:
                        review['movieName'] = movie.get('movieName', 'Unknown Movie')
                        review['year'] = movie.get('releaseDate', 'Unknown')[:4] if movie.get('releaseDate') else 'Unknown'
                except:
                    pass
            
            if review.get('createdAt'):
                try:
                    dt = datetime.fromisoformat(review['createdAt'].replace('Z', '+00:00'))
                    review['createdAt'] = dt.strftime('%d-%m-%Y')
                except:
                    pass
        
        reviews = convert_decimal(reviews)
        
        return {
            "statusCode": 200,
            "body": json.dumps(reviews)
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }