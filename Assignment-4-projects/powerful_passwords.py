import hashlib

def hash_password(password):
    password_bytes = password.encode('utf-8')

    sha256 = hashlib.sha256()

    sha256.update(password_bytes)
    
    return sha256.hexdigest()

def login(email, password_to_check, stored_logins):
    if email in stored_logins:
        hashed_password_to_check = hash_password(password_to_check)
        stored_hashed_password = stored_logins[email]
        return hashed_password_to_check == stored_hashed_password
    
    return False

def main():
    stored_logins = {
        'test@example.com': '9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08', # hash for 'password'
        'user@gmail.com': '5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8', # hash for 'hello'
        'admin@website.com': 'ef92b778bafe771e89245b89ec7db4c56805525c33f27123d6a99abc2ba97669' # hash for '12345'
    }

    print("Attempting to log in as test@example.com with password 'password'")
    if login('test@example.com', 'password', stored_logins):
        print("Login successful!")
    else:
        print("Login failed.")

    print("-" * 20)

    print("Attempting to log in as user@gmail.com with password 'world'")
    if login('user@gmail.com', 'world', stored_logins):
        print("Login successful!")
    else:
        print("Login failed.")
        
    print("-" * 20)

    print("Attempting to log in as fake@email.com with password 'password'")
    if login('fake@email.com', 'password', stored_logins):
        print("Login successful!")
    else:
        print("Login failed.")

if __name__ == '__main__':
    main()