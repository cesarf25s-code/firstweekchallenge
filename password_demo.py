from werkzeug.security import generate_password_hash, check_password_hash

def make_password_hash(password):
    return generate_password_hash(
        password,
        method="pbkdf2:sha256"
    )

def verify_password(stored_hash, candidate_password):
    return check_password_hash(
        stored_hash,
        candidate_password
    )
sample_password = "maple-7"

stored_hash = make_password_hash(sample_password)

correct_result = verify_password(stored_hash, "maple-7")
incorrect_result = verify_password(stored_hash,"wrong-password")

print("Stored hash:", stored_hash)
print("Correct candidate:", correct_result)
print("incorrect candidate:", incorrect_result)
print("Hash equals plaintext:",stored_hash == sample_password)
