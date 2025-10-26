import os
from typing import Optional, Type, Any

def load_env(env_path: str = '.env') -> bool:
    """
    Loads environment variables from a .env file into os.environ.

    Args:
        env_path: The path to the .env file. Defaults to '.env'.

    Returns:
        True if the file was loaded successfully, False otherwise.
    """
    try:
        with open(env_path, 'r') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#') or '=' not in line:
                    continue
                key, value = line.split('=', 1)
                key = key.strip()
                value = value.strip()
                # Remove surrounding quotes if they exist
                if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
                    value = value[1:-1]
                os.environ.setdefault(key, value)
        return True
    except FileNotFoundError:
        # It's okay if the .env file doesn't exist, not an error
        return False

def get_config(key: str, default: Any = None, cast_to: Optional[Type] = None) -> Any:
    """
    Retrieves a configuration value from environment variables.

    Args:
        key: The name of the environment variable.
        default: The default value to return if the key is not found or casting fails.
        cast_to: The type to cast the value to (e.g., int, bool, float).

    Returns:
        The configuration value, optionally cast to a specific type.
    """
    value = os.environ.get(key)

    if value is None:
        return default

    if cast_to:
        if cast_to == bool:
            # Handle boolean casting for various string representations
            return value.lower() in ('true', '1', 't', 'y', 'yes')
        try:
            return cast_to(value)
        except (ValueError, TypeError):
            # If casting fails, fall back to the provided default
            return default

    return value
