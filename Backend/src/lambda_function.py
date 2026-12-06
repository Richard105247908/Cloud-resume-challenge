import json
import os
import boto3

def get_table():
    dynamodb = boto3.resource('dynamodb', region_name=os.environ.get('AWS_REGION', 'eu-west-2'))
    table_name = os.environ.get('TABLE_NAME', 'visitor-counter-sam')
    return dynamodb.Table(table_name)

def lambda_handler(event, context):
    table = get_table()
    response = table.update_item(
        Key={'id': '1'},
        UpdateExpression='SET #v = if_not_exists(#v, :start) + :inc',
        ExpressionAttributeNames={'#v': 'views'},
        ExpressionAttributeValues={':inc': 1, ':start': 0},
        ReturnValues='UPDATED_NEW'
    )
    
    views = int(response['Attributes']['views'])
    
    return {
        'statusCode': 200,
        'headers': {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Allow-Methods': 'OPTIONS,GET'
        },
        'body': json.dumps({'views': views})
    }
