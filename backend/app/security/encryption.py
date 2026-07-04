# =========================================================
# HantaV00 - Encryption Service
# =========================================================

# Fernet encryption
from cryptography.fernet import Fernet

import os


# =========================================================
# Encryption secret key
# IMPORTANT:
# In production this key must come
# from environment variables
# =========================================================
SECRET_ENCRYPTION_KEY = os.getenv(
    "ENCRYPTION_KEY"
)

# Generate temporary key if absent
if not SECRET_ENCRYPTION_KEY:

    SECRET_ENCRYPTION_KEY = Fernet.generate_key()

    # Convert bytes to string
    if isinstance(
        SECRET_ENCRYPTION_KEY,
        bytes
    ):
        SECRET_ENCRYPTION_KEY = (
            SECRET_ENCRYPTION_KEY.decode()
        )


# Fernet requires bytes
cipher = Fernet(
    SECRET_ENCRYPTION_KEY.encode()
)


# =========================================================
# Encrypt sensitive data
# =========================================================
def encrypt_data(data: str):

    encrypted_data = cipher.encrypt(
        data.encode()
    )

    return encrypted_data.decode()


# =========================================================
# Decrypt sensitive data
# =========================================================
def decrypt_data(
    encrypted_data: str
):

    decrypted_data = cipher.decrypt(
        encrypted_data.encode()
    )

    return decrypted_data.decode()