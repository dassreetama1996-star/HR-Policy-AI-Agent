
import hashlib
import secrets
import hmac

from database import get_connection


ITERATIONS = 600000


# Generate a secure password hash
def hash_password(password):

    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS
    )

    return (
        f"pbkdf2_sha256${ITERATIONS}$"
        f"{salt.hex()}${password_hash.hex()}"
    )


# Verify the entered password
def verify_password(password, stored_hash):

    try:

        algorithm, iterations, salt, saved_hash = (
            stored_hash.split("$")
        )

        if algorithm != "pbkdf2_sha256":
            return False

        calculated_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            bytes.fromhex(salt),
            int(iterations)
        )

        return hmac.compare_digest(
            calculated_hash.hex(),
            saved_hash
        )

    except (ValueError, TypeError):

        return False


# Authenticate the user
def authenticate(username, password):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:

        query = """
        SELECT employee_id,
               username,
               password_hash,
               role
        FROM users
        WHERE username = %s
        AND is_active = TRUE
        """

        cursor.execute(query, (username,))

        user = cursor.fetchone()

        if user and verify_password(
            password,
            user["password_hash"]
        ):

            user.pop("password_hash")

            return user

        return None

    finally:

        cursor.close()
        conn.close()
