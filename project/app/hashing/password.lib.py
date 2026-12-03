from pwdlib import PasswordHash



password_hash = PasswordHash.recommended()
hash333 = password_hash.hash("herminetincture")
print(hash333)

my_password_false = "herminetincture1"
my_password_true = "herminetincture"

is_valid = password_hash.verify(my_password_false, hash333)
print(is_valid)

is_valid2 = password_hash.verify(my_password_true, hash333)
print(is_valid2)