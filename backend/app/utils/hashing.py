from passlib.context import CryptContext


# Password hash karne ke liye bcrypt use karo
pwd_context=CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


# Creates the hashed password
def hash_password(password:str):
    return pwd_context.hash(password)


# Verify whether plain password and hashed password matches or not

def verify_password(
        plain_password,
        hashed_password
):
    return pwd_context.verify(
        plain_password,hashed_password
    )