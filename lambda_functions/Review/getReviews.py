import os
import boto3
import json
from decimal import Decimal
from dotenv import load_dotenv

load_dotenv()

REVIEW_DDB_TABLE_NAME = os.getenv("REVIEW_DDB_TABLE")
AWS_REGION = os.getenv("AWS_REGION")
DDB_RESOURCE = boto3.resource('dynamodb', region_name=AWS_REGION)
REVIEW_DDB_TABLE = DDB_RESOURCE.Table(REVIEW_DDB_TABLE_NAME)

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
        
        # Convert Decimal objects to float for JSON serialization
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