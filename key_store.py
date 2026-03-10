import os
import json
import base64
import secrets
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import win32crypt

# Simple file-backed key store that encrypts secrets and rotates the data-key on each access.
# WARNING: This is a pragmatic, no-infrastructure example. For production use, use a
# real KMS (Azure Key Vault, AWS KMS, Google KMS, HashiCorp Vault) and OS-provided
# secret storage.

STORE_DIR = Path(__file__).parent / "keys"
METADATA = STORE_DIR / "metadata.json"

def _derive_master_key_from_passphrase(passphrase: str, salt: bytes) -> bytes:
    kdf = Scrypt(salt=salt, length=32, n=2**14, r=8, p=1)
    return kdf.derive(passphrase.encode())

class KeyStore:
    def __init__(self, passphrase: str = None):
        STORE_DIR.mkdir(exist_ok=True)
        # If a passphrase is provided, use it; otherwise use DPAPI-protected master key.
        self.passphrase = passphrase
        if METADATA.exists():
            with open(METADATA, "r") as f:
                self.meta = json.load(f)
        else:
            salt = secrets.token_bytes(16)
            self.meta = {"salt": base64.b64encode(salt).decode(), "keys": {}, "dpapi_master": None}
            self._write_meta()

    def _write_meta(self):
        with open(METADATA, "w") as f:
            json.dump(self.meta, f, indent=2)

    def _master_key(self) -> bytes:
        # Prefer DPAPI-protected master key when available
        if self.meta.get("dpapi_master") and not self.passphrase:
            enc = base64.b64decode(self.meta["dpapi_master"])
            descr, plain = win32crypt.CryptUnprotectData(enc, None, None, None, 0)
            return plain
        if not self.passphrase:
            raise ValueError("No passphrase provided and no DPAPI master key stored.")
        salt = base64.b64decode(self.meta["salt"])
        return _derive_master_key_from_passphrase(self.passphrase, salt)

    def store_master_with_dpapi(self, master_key: bytes = None):
        """Protect and store a random master key with Windows DPAPI (current user scope)."""
        if master_key is None:
            master_key = secrets.token_bytes(32)
        blob = win32crypt.CryptProtectData(master_key, None, None, None, None, 0)
        self.meta["dpapi_master"] = base64.b64encode(blob).decode()
        self._write_meta()
        return master_key

    def _encrypt_with_data_key(self, data_key: bytes, plaintext: bytes) -> dict:
        aesgcm = AESGCM(data_key)
        nonce = secrets.token_bytes(12)
        ct = aesgcm.encrypt(nonce, plaintext, None)
        return {"nonce": base64.b64encode(nonce).decode(), "ct": base64.b64encode(ct).decode()}

    def _decrypt_with_data_key(self, data_key: bytes, payload: dict) -> bytes:
        aesgcm = AESGCM(data_key)
        nonce = base64.b64decode(payload["nonce"])
        ct = base64.b64decode(payload["ct"])
        return aesgcm.decrypt(nonce, ct, None)

    def _wrap_data_key(self, master_key: bytes, data_key: bytes) -> str:
        # simple XOR-based wrapping is NOT used; use AESGCM with derived key
        aesgcm = AESGCM(master_key)
        nonce = secrets.token_bytes(12)
        wrapped = aesgcm.encrypt(nonce, data_key, None)
        return base64.b64encode(nonce + wrapped).decode()

    def _unwrap_data_key(self, master_key: bytes, wrapped_b64: str) -> bytes:
        raw = base64.b64decode(wrapped_b64)
        nonce = raw[:12]
        wrapped = raw[12:]
        aesgcm = AESGCM(master_key)
        return aesgcm.decrypt(nonce, wrapped, None)

    def store_secret(self, name: str, secret: bytes):
        # create a fresh data key and encrypt secret
        data_key = AESGCM.generate_key(bit_length=256)
        payload = self._encrypt_with_data_key(data_key, secret)
        master = self._master_key()
        wrapped = self._wrap_data_key(master, data_key)
        entry = {"wrapped_data_key": wrapped, "payload": payload}
        # write to file
        (STORE_DIR / f"{name}.json").write_text(json.dumps(entry))
        # record metadata version
        self.meta["keys"][name] = {"rotations": 1}
        self._write_meta()

    def get_secret(self, name: str) -> bytes:
        path = STORE_DIR / f"{name}.json"
        if not path.exists():
            raise KeyError("Secret not found")
        entry = json.loads(path.read_text())
        master = self._master_key()
        data_key = self._unwrap_data_key(master, entry["wrapped_data_key"])
        # decrypt
        plaintext = self._decrypt_with_data_key(data_key, entry["payload"]).decode()
        # rotate: generate a new data key and re-encrypt
        new_data_key = AESGCM.generate_key(bit_length=256)
        new_payload = self._encrypt_with_data_key(new_data_key, plaintext.encode())
        new_wrapped = self._wrap_data_key(master, new_data_key)
        new_entry = {"wrapped_data_key": new_wrapped, "payload": new_payload}
        path.write_text(json.dumps(new_entry))
        # update metadata
        self.meta["keys"].setdefault(name, {})
        self.meta["keys"][name]["rotations"] = self.meta["keys"][name].get("rotations", 0) + 1
        self._write_meta()
        return plaintext.encode()

if __name__ == "__main__":
    # quick demo (DO NOT store real production secrets using only a passphrase)
    ks = KeyStore(passphrase="change-this-to-a-strong-passphrase")
    ks.store_secret("api_key", b"super-secret-value")
    s = ks.get_secret("api_key")
    print("Retrieved:", s)
    s2 = ks.get_secret("api_key")
    print("Retrieved after rotation:", s2)
