import os

def main():
    # Public variable (set in env:)
    public_msg = os.getenv("PUBLIC_MESSAGE", "No public message found")
    # Secret variable (injected via secrets)
    secret_key = os.getenv("MY_SECRET_KEY", "No secret set")

    print(f"Public says: {public_msg}")
    if secret_key:
        print(f"Secret length is: {len(secret_key)}")
    else:
        print("Secret key is not set.")

if __name__ == "__main__":
    main()
