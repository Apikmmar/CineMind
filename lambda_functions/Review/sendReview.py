import os
import uuid
import boto3
import json
import time
from datetime import datetime
from dotenv import load_dotenv
from prompt import prompt

load_dotenv()

REVIEW_DDB_TABLE_NAME = os.getenv("REVIEW_DDB_TABLE")
AWS_REGION = os.getenv("AWS_REGION")
BEDROCK_MODEL_ID = os.getenv("BEDROCK_MODEL_ID")

DDB_RESOURCE = boto3.resource('dynamodb', region_name=AWS_REGION)
REVIEW_DDB_TABLE = DDB_RESOURCE.Table(REVIEW_DDB_TABLE_NAME)
BEDROCK_CLIENT = boto3.client('bedrock-runtime', region_name=AWS_REGION)

def lambda_handler(event, context):
    try:
        arguments = event.get('arguments')
        
        movie_id = arguments.get('movie_id')
        user_review = arguments.get('user_review')
        
        analysis = analyze_review(user_review)
        
        review_id = str(uuid.uuid4())
        now = datetime.now().strftime('%Y-%m-%dT%H:%M:%S.%fZ')
        
        payload = {
            'review_id': review_id,
            'movie_id': movie_id,
            'user_review': user_review,
            'review_summary': analysis.get('summary', 'N/A'),
            'rating': analysis.get('rating'),
            'sentiment': analysis.get('sentiment'),
            'justification': analysis.get('justification'),
            'createdAt': now,
            'updatedAt': now,
        }
        
        REVIEW_DDB_TABLE.put_item(Item=payload)
        
        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Review Successfully Submitted",
                "analysis": analysis
            })
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }

def analyze_review(user_review):
    formatted_prompt = prompt.replace("{{review}}", user_review)
    
    request_body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 1000,
        "messages": [
            {
                "role": "user",
                "content": formatted_prompt
            }
        ]
    }
    
    max_retries = 3
    for attempt in range(max_retries):
        try:
            response = BEDROCK_CLIENT.invoke_model(
                modelId=BEDROCK_MODEL_ID,
                body=json.dumps(request_body)
            )
            
            response_body = json.loads(response['body'].read())
            content = response_body['content'][0]['text']
            
            return json.loads(content)
            
        except Exception as e:
            if "ThrottlingException" in str(e) and attempt < max_retries - 1:
                wait_time = (2 ** attempt) + 1
                time.sleep(wait_time)
                continue
            else:
                raise e