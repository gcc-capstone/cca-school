import base64
from cryptography.fernet import Fernet, InvalidToken
from pwdlib import PasswordHash
from pwdlib.hashers.argon2 import Argon2Hasher
from pwdlib.exceptions import UnknownHashError, HashVerificationError

class PasswordHasher():

    def __init__(self, pepper: bytes):
        self._fernet = Fernet(base64.urlsafe_b64encode(pepper))
        self._argon = PasswordHash((Argon2Hasher(),))

    def hash(self, pwd: str) -> str:
        """Encrypts the password into a string"""
        argonHash = self._argon.hash(pwd)
        fernetString = self._fernet.encrypt(argonHash.encode()).decode()
        return fernetString

    def checkPassword(self, pwd: str, hashedPassword: str) -> bool:
        """Check to see if the entered password matches the stored password"""
        try:
            argonHash = self._fernet.decrypt(hashedPassword.encode()).decode()
        except InvalidToken, UnknownHashError, HashVerificationError:
            return False
        return self._argon.verify(pwd, argonHash)
