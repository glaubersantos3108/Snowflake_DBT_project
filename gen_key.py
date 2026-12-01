import os
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

ssh_dir = os.path.expanduser("~/.ssh")
os.makedirs(ssh_dir, exist_ok=True)

key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

priv = key.private_bytes(
    serialization.Encoding.PEM,
    serialization.PrivateFormat.PKCS8,
    serialization.NoEncryption(),
)
pub = key.public_key().public_bytes(
    serialization.Encoding.PEM,
    serialization.PublicFormat.SubjectPublicKeyInfo,
)

with open(os.path.join(ssh_dir, "snowflake_key.p8"), "wb") as f:
    f.write(priv)
with open(os.path.join(ssh_dir, "snowflake_key.pub"), "wb") as f:
    f.write(pub)

# chave pública em uma linha, sem header/footer, pronta para o Snowflake
print("".join(pub.decode().splitlines()[1:-1]))