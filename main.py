import os

def main():
    # Public variable (set in env:)
    public_msg = os.getenv("PUBLIC_MESSAGE", "No public message found")
    # Secret variable (injected via secrets)
    secret_key = os.getenv("MY_SECRET_KEY", "No secret set")

    print(f"Public says: {public_msg}")
    print(f"Secret length is: {len(secret_key)}")

if __name__ == "__main__":
    main()
