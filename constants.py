from typing import Final, Dict, Any

# define system configuration constraints
MAX_RETRIES: Final[int] = 3
DEFAULT_TIMEOUT: Final[float] = 30.0
SUPPORTED_ENCODINGS: Final[tuple] = ('utf-8', 'ascii', 'latin-1')

# error codes and descriptive mapping for robust handling
ERR_NETWORK: Final[int] = 1001
ERR_VALIDATION: Final[int] = 1002
ERR_TIMEOUT: Final[int] = 1003

ERROR_MESSAGES: Final[Dict[int, str]] = {
    ERR_NETWORK: 'network connection failed, check connectivity',
    ERR_VALIDATION: 'input validation failed, invalid data format',
    ERR_TIMEOUT: 'operation timed out, server not responding'
}

def get_error_message(code: int, default: str = 'unknown error') -> str:
    """
    retrieves human-readable error messages based on provided codes
    returns default message if code is not found in mapping
    """
    return ERROR_MESSAGES.get(code, default)

# validation thresholds for system resources
MIN_BUFFER_SIZE: Final[int] = 1024
MAX_BUFFER_SIZE: Final[int] = 10485760

# environment context settings
ENV_PRODUCTION: Final[str] = 'prod'
ENV_DEVELOPMENT: Final[str] = 'dev'
VALID_ENVIRONMENTS: Final[set] = {ENV_PRODUCTION, ENV_DEVELOPMENT}