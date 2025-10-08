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
        
        movieId = arguments.get('movieId')
        now = datetime.now().strftime('%Y-%m-%dT%H:%M:%S.%fZ')
        
        if not movieId:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "movieId is required"})
            }
        
        update_expression = "SET "
        expression_attribute_values = {}
        expression_parts = []
            
        fields = {
            'movieName': ':name', 
            'description': ':desc', 
            'genre': ':genre', 
            'director': ':dir', 
            'releaseDate': ':date',
            'updatedAt': now,
        }
        
        for field, placeholder in fields.items():
            if arguments.get(field):
                expression_parts.append(f"{field} = {placeholder}")
                expression_attribute_values[placeholder] = arguments.get(field)
        
        if not expression_parts:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "No fields to update"})
            }
        
        update_expression += ", ".join(expression_parts)
        
        MOVIE_DDB_TABLE.update_item(
            Key={'movie_id': movieId},
            UpdateExpression=update_expression,
            ExpressionAttributeValues=expression_attribute_values
        )
        
        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Movie Successfully Updated"})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
