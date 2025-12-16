import json
import uuid
import time
from datetime import datetime, timedelta
import random
import string

def generate_random_suffix():
    """Generate random 5-character suffix"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))

def handler(event, context):
    try:
        if event['httpMethod'] != 'POST':
            return {
                'statusCode': 405,
                'body': json.dumps({'error': 'Method not allowed'})
            }
        
        data = json.loads(event['body'])
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        
        if not name or not email:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Name and email are required'})
            }
        
        # Generate key in format: NIKU-AYAN--173-XXXXX
        key_id = str(uuid.uuid4().int)[:8]
        random_suffix = generate_random_suffix()
        key = f"NIKU-AYAN--173-{random_suffix}"
        
        # Calculate expiration (24 hours from now)
        expires = int((datetime.now() + timedelta(hours=24)).timestamp() * 1000)
        
        # In a real app, store this in a database
        key_data = {
            'key': key,
            'name': name,
            'email': email,
            'generated': int(time.time() * 1000),
            'expires': expires,
            'active': True
        }
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'success': True,
                'key': key,
                'expires': expires,
                'message': 'Key generated successfully'
            })
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }