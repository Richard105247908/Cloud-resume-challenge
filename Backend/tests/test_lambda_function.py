import json
import os
import sys
import boto3
import pytest
from moto import mock_aws

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
import lambda_function as app

@mock_aws
def test_lambda_handler_increments_views():
    os.environ['TABLE_NAME'] = 'test-visitor-counter'
    os.environ['AWS_REGION'] = 'eu-west-2'

    dynamodb = boto3.resource('dynamodb', region_name='eu-west-2')
    dynamodb.create_table(
        TableName='test-visitor-counter',
        KeySchema=[{'AttributeName': 'id', 'KeyType': 'HASH'}],
        AttributeDefinitions=[{'AttributeName': 'id', 'AttributeType': 'S'}],
        BillingMode='PAY_PER_REQUEST'
    )

    # First visit should initialize views to 1
    response1 = app.lambda_handler({}, {})
    assert response1['statusCode'] == 200
    assert json.loads(response1['body']) == {'views': 1}

    # Second visit should increment views to 2
    response2 = app.lambda_handler({}, {})
    assert response2['statusCode'] == 200
    assert json.loads(response2['body']) == {'views': 2}
