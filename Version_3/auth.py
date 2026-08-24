import sqlite3
import hashlib
import hmac
import secrets 

from database import get_connection

#Number of times the PBKDF will be hashing the password
#highernumber means that the password would be harder to crack
HASH_ITERATIONS = 200_000

def _hash_password(password, salt):
    # hasing the password using PBKDF2 with SHA-256
    #the salts make idenital passwords to produce the different hashes
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        HASH_ITERATIONS
    )
    #convert the hashed bytes into hexadecimal string
    return digest.hex()
'''Generates a random 16-byte salt for a password'''
def _new_salt():
    return secrets.token_bytes(16)


def register_user(username,password):
    if len(password) < 7:
        return False
    #generates a random salt for this user
    salt = _new_salt()
    #hashing the password using the salt
    password_hash = _hash_password(password, salt)
    
    try:
    
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO Users (Username, Salt, PasswordHash) VALUES (?, ?, ?)",
                (username, salt.hex(), password_hash)
            )
            conn.commit()
            
            return True 
    except sqlite3.IntegrityError:
        return False    
    
    
def verify_login(username,password):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("""SELECT UserID,
                    Username, Salt,
                    PasswordHash 
                    FROM Users WHERE Username
                    = ? """, 
                    (username,))
        
        user = cur.fetchone()
        
        if user is None:
            return None
        
        user_id = user[0]
        stored_username = user[1]   
        salt_hex = user[2]
        stored_hash = user[3]
        
        salt = bytes.fromhex(salt_hex)
        
        attempted_hash = _hash_password(password, salt) 
        
        
        if hmac.compare_digest(attempted_hash, stored_hash):
            return user_id, stored_username
        else:
            return None
        
        
def change_password(username, new_password):
    
    salt = _new_salt()
    password_hash = _hash_password(new_password, salt)
    
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
                "UPDATE Users SET Password = ? WHERE Username = ?",
                (password_hash, username, salt.hex())
            )
        conn.commit()
        
        return cur.rowcount > 0  
        # Returns True if a row was updated, False otherwise
        
        
        #test 
        
if __name__ == "__main__":
    print("Registering user 'testuser' with password 'password123'")
    get_connection()  
    
    created = register_user("testuser", "password123")
    print("User registered successfully.")
    if register_user("testuser", "password123"):
        print("User registered successfully.")
    else:
        print("Username already exists.")
        correct_login = verify_login("testuser", "password123")
        print("Login successful." if correct_login else "Login failed.")
        wrong_login = verify_login("testuser", "wrongpassword")
        print("wrong password login successful.")            
            
                

        
        
            
            
        