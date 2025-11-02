import sys
import os

from app.firebase_admin import set_custom_claims


def main():

    if len(sys.argv) != 3:
        print("Usage: python scripts/set_custom_claims.py <uid> <role>")
        print("Example: python scripts/set_custom_claims.py abc123xyz admin")
        sys.exit(1)
    
    uid = sys.argv[1]
    role = sys.argv[2]
    
    valid_roles = ["admin", "editor", "viewer"]
    if role not in valid_roles:
        print(f"Invalid role: {role}")
        print(f"Valid roles: {', '.join(valid_roles)}")
        sys.exit(1)
    
    set_custom_claims(uid, role)


if __name__ == "__main__":
    main()