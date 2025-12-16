import json
import time

# Simulated database (in production, use a real database)
keys_database = {}

def handler(event, context):
    try:
        if event['httpMethod'] != 'POST':
            return {
                'statusCode': 405,
                'body': json.dumps({'error': 'Method not allowed'})
            }
        
        data = json.loads(event['body'])
        key = data.get('key', '').strip()
        
        if not key:
            return {
                'statusCode': 400,
                'body': json.dumps({'valid': False, 'message': 'No key provided'})
            }
        
        # Check key format
        if not key.startswith('NIKU-AYAN--173-'):
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'valid': False,
                    'message': 'Invalid key format'
                })
            }
        
        # In a real app, check against database
        current_time = int(time.time() * 1000)
        
        # For demo purposes, accept any key with correct format
        # and show sample data
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'valid': True,
                'key': key,
                'name': 'Demo User',
                'email': 'demo@example.com',
                'generated': current_time - 3600000,  # 1 hour ago
                'expires': current_time + 82800000,   # 23 hours from now
                'active': True,
                'message': 'Key is valid'
            })
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }