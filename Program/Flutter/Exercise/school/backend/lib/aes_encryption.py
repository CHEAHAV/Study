import base64
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.exceptions import InvalidTag

def generate_key(key_size: int = 32) -> bytes:
    """
    Generate a secure random key for AES.
    
    Args:
        key_size (int): Length of the key in bytes (default 32 for AES-256).
    
    Returns:
        bytes: The generated key.
    """
    try:
        return secrets.token_bytes(key_size)
    except Exception as e:
        raise RuntimeError(f"Failed to generate key: {str(e)}")

def encrypt(plaintext: str, key: str | bytes) -> str:
    """
    Encrypt plaintext using AES-GCM.
    
    Args:
        plaintext (str): The string to encrypt.
        key (str | bytes): The AES key as string or bytes.
    
    Returns:
        str: Base64-encoded string containing nonce + tag + ciphertext.
    
    Raises:
        ValueError: If key length is invalid or input is malformed
        RuntimeError: If encryption fails
    """
    try:
        # Convert your specific key to bytes if it's a string
        # Handle both string and bytes keys
        key_bytes = __convert_key(key)

        if len(key_bytes) not in (16, 24, 32):
            raise ValueError("Key must be 16, 24, or 32 bytes long")
        nonce = secrets.token_bytes(12)
        cipher = Cipher(algorithms.AES(key_bytes), modes.GCM(nonce))
        encryptor = cipher.encryptor()
        
        ciphertext = encryptor.update(plaintext.encode('utf-8')) + encryptor.finalize()
        encrypted_data = nonce + encryptor.tag + ciphertext

        return base64.b64encode(encrypted_data).decode('utf-8')
    except ValueError as e:
        raise ValueError(f"Invalid input parameters: {str(e)}")
    except Exception as e:
        raise RuntimeError(f"Encryption failed: {str(e)}")

def decrypt(encoded_data: str, key: bytes) -> str:
    """
    Decrypt data encrypted by AES-GCM.
    
    Args:
        encoded_data (str): Base64-encoded string containing nonce + tag + ciphertext.
        key (bytes): The AES key.
    
    Returns:
        str: The decrypted plaintext.
    
    Raises:
        ValueError: If input data is malformed or key is invalid
        InvalidTag: If authentication tag verification fails
        RuntimeError: If decryption fails for other reasons
    """
    try:
        key = __convert_key(key)
        if len(key) not in (16, 24, 32):
            raise ValueError("Key must be 16, 24, or 32 bytes long")
        encrypted_data = base64.b64decode(encoded_data)
        
        nonce = encrypted_data[:12]
        tag = encrypted_data[12:28]
        ciphertext = encrypted_data[28:]
        
        cipher = Cipher(algorithms.AES(key), modes.GCM(nonce, tag))
        decryptor = cipher.decryptor()
        
        plaintext_bytes = decryptor.update(ciphertext) + decryptor.finalize()
        return plaintext_bytes.decode('utf-8')
    except InvalidTag:
        raise InvalidTag("Decryption failed: Authentication tag mismatch")
    except ValueError as e:
        raise ValueError(f"Invalid input data: {str(e)}")
    except Exception as e:
        raise RuntimeError(f"Decryption failed: {str(e)}")
    
def __convert_key(key: str | bytes) -> bytes:
    """
    Convert the key to bytes if it's a string.
    
    Args:
        key (str | bytes): The key to convert.
    
    Returns:
        bytes: The converted key.
    
    Raises:
        ValueError: If the key is not a string or bytes
    """
    if isinstance(key, str):
        return bytes.fromhex(key)
    elif isinstance(key, bytes):
        return key
    else:
        raise ValueError("Key must be either string or bytes")