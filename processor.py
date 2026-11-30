import logging

# Configure logging for the processor module
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def validate_input(data: dict) -> bool:
    """Ensures data contains mandatory fields before processing."""
    required_keys = {'id', 'payload', 'type'}
    if not all(k in data for k in required_keys):
        return False
    if not isinstance(data['id'], int):
        return False
    return True

def process_stream(data_stream: list):
    """Main processing loop with input validation."""
    for entry in data_stream:
        try:
            if not validate_input(entry):
                logger.warning(f"Skipping invalid entry: {entry}")
                continue
            
            # Simulate core business logic execution
            result = entry['payload']
            logger.info(f"Successfully processed ID {entry['id']}: {result}")
            
        except Exception as e:
            logger.error(f"Unexpected error processing entry: {e}")

if __name__ == '__main__':
    sample_data = [
        {'id': 1, 'payload': 'test_data', 'type': 'A'},
        {'id': 'invalid', 'payload': 'oops', 'type': 'B'},
        {'id': 3, 'payload': 'valid_data', 'type': 'C'}
    ]
    process_stream(sample_data)