import os
from decimal import Decimal

import boto3
from boto3.dynamodb.conditions import Attr
from flask import Flask, jsonify, request

app = Flask(__name__)

TABLE_NAME = os.environ.get("PROPERTY_TABLE_NAME", "Properties")
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")

dynamodb = boto3.resource("dynamodb", region_name=AWS_REGION)
table = dynamodb.Table(TABLE_NAME)


def convert_decimals(value):
    """Convert DynamoDB Decimal values into JSON-compatible numbers."""
    if isinstance(value, list):
        return [convert_decimals(item) for item in value]

    if isinstance(value, dict):
        return {key: convert_decimals(item) for key, item in value.items()}

    if isinstance(value, Decimal):
        if value % 1 == 0:
            return int(value)
        return float(value)

    return value


def load_properties(city=None, limit=50):
    """Retrieve up to the requested number of properties from DynamoDB."""
    rows = []
    scan_kwargs = {"Limit": limit}

    if city:
        scan_kwargs["FilterExpression"] = Attr("L_City").eq(city)

    while len(rows) < limit:
        response = table.scan(**scan_kwargs)
        rows.extend(response.get("Items", []))

        if "LastEvaluatedKey" not in response:
            break

        scan_kwargs["ExclusiveStartKey"] = response["LastEvaluatedKey"]

    return convert_decimals(rows[:limit])


@app.route("/health")
def health():
    return jsonify(status="ok", version="2.0")


@app.route("/properties")
def list_properties():
    city = request.args.get("city")
    rows = load_properties(city=city)
    return jsonify(rows)


@app.route("/properties/<listing_id>")
def get_property(listing_id):
    response = table.get_item(
        Key={"L_ListingID": listing_id}
    )

    item = response.get("Item")

    if not item:
        return jsonify(error="not found"), 404

    return jsonify(convert_decimals(item))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
