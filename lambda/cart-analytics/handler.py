import json
import logging
from datetime import datetime, timezone

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    """
    Triggered automatically by Amazon DynamoDB Streams
    whenever a shopper adds, updates, or removes an item in the cart.
    """
    records = event.get("Records", [])
    processed = 0

    for record in records:
        event_name = record.get("eventName")  # INSERT, MODIFY, REMOVE
        dynamodb_data = record.get("dynamodb", {})
        keys = dynamodb_data.get("Keys", {})
        new_image = dynamodb_data.get("NewImage", {})

        audit_entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "action": event_name,
            "cart_keys": keys,
            "item_snapshot": new_image,
            "source": "retail-store-dynamodb-stream",
        }

        logger.info("CART_ANALYTICS_EVENT: %s", json.dumps(audit_entry))
        processed += 1

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Cart stream events processed successfully",
            "records_processed": processed,
        }),
    }