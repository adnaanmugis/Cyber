import string
import secrets

def generate_string_password(length=16):
  #let's define characters set for password generation
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_chars = string.punctuation

   #let's combine all character sets
    all_chars = lowercase + uppercase + digits + special_chars

    #ensure that the password length is at least 12
    length = max(length, 12)

    #generate the password securely using secrets module
    password = ''.join(secrets.choice(all_chars) for _ in range(length))

    return password


#let's try it
password=generate_string_password()
print("Generated Password:", password)