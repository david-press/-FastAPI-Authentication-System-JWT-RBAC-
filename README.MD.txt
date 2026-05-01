🔐 FastAPI Authentication System (JWT + RBAC)

Overview

This project implements a secure authentication system using:

- JWT (JSON Web Tokens)
- Password hashing (bcrypt via Passlib)
- Role-Based Access Control (RBAC)
- Dependency-based request protection

---

⚙️ Core Stack

- FastAPI (API framework)
- passlib (password hashing)
- python-jose (JWT encoding/decoding)
- bcrypt (hashing algorithm)
- SQLAlchemy (ORM)

---

🔑 Authentication Flow

1. Signup

- User provides "name" and "password"
- Password is hashed using bcrypt
- User stored in DB

---

2. Login

- Credentials verified using hashed password
- JWT token created with:
  {
  "sub": "user_id",
  "role": "user",
  "exp": "expiration_time"
}

---

3. Token Usage

- Client sends:
  Authorization: Bearer <token>
- Backend decodes token
- Extracts user identity ("sub")
- Grants access

---

🔐 Password Security

hash_password(password)
verify_password(plain, hashed)

- Uses bcrypt (secure, salted hashing)
- Max password length: 72 bytes (bcrypt limitation)

---

🎫 JWT Token Creation

create_access_token(data: dict)

- Adds expiration ("exp")
- Signs with SECRET_KEY
- Algorithm: HS256

---

👤 get_current_user (Core Logic)

Responsible for:

- Extracting token
- Decoding JWT
- Fetching user from DB

---

⚠️ Critical Design Rule

❌ Do NOT pass "user_id" in endpoints
✅ Always derive user from JWT

---

🛡️ Role-Based Access Control (RBAC)

Roles:

- "user"
- "admin"

Token includes role:

{
  "sub": "user_id",
  "role": "admin"
}

Route protection:

Depends(require_role("admin"))

---

🔥 Errors You Encountered (and Why)

---

❌ Error 1:

AttributeError: module 'bcrypt' has no attribute '__about__'

Cause:

- Incompatible versions between:
  - passlib
  - bcrypt

Fix:

pip install passlib[bcrypt]==1.7.4 bcrypt==3.2.0

---

❌ Error 2:

No module named passlib

Cause:

- Installed in wrong Python environment

Fix:

python -m pip install passlib

---

❌ Error 3:

HTTPAuthorizationCredentials has no attribute rsplit

Cause:

- Switched to HTTPBearer
- Still treating token as string

---

⚠️ AUTH SCHEME CONFUSION (IMPORTANT)

Option 1 — OAuth2PasswordBearer (Recommended)

token: str = Depends(OAuth2PasswordBearer(...))

✔ Returns raw token string
✔ Simpler
✔ Standard for FastAPI

---

Option 2 — HTTPBearer

token: HTTPAuthorizationCredentials = Depends(HTTPBearer())

Returns:

{
  "scheme": "Bearer",
  "credentials": "token_here"
}

Must use:

token.credentials

---

❗ Key Difference

Feature| OAuth2PasswordBearer| HTTPBearer
Return type| string| object
Simplicity| ✅ high| ❌ lower
Swagger UI| confusing| cleaner
Recommended| ✅ YES| ⚠️ only if needed

---

🧠 Why HTTPBearer was used

- To simplify Swagger UI (direct token input)
- Avoid OAuth login form confusion

BUT:

- Introduced complexity in backend
- Required ".credentials" handling

---

📌 Final Recommendation

Use:

OAuth2PasswordBearer

Because:

- Cleaner backend logic
- Standard FastAPI approach
- Fewer hidden bugs

---

🧪 Swagger Usage

Steps:

1. Call "/login"
2. Copy "access_token"
3. Click Authorize
4. Paste token

If using HTTPBearer:

paste token only

If using OAuth2:

paste: Bearer <token>

---

🚨 Common Mistakes

- Mixing auth types (OAuth2 + HTTPBearer)
- Treating token object as string
- Passing user_id manually
- Installing packages globally (no isolation)
- Ignoring dependency conflicts

---

🧭 System Architecture

Client → Login → JWT → Protected Route
                     ↓
              get_current_user
                     ↓
                DB Lookup
                     ↓
              Authorized Access

---

🔚 Bottom Line

This system is now:

- Secure (hashed passwords)
- Stateless (JWT-based)
- Scalable (no session storage)
- Extendable (RBAC ready)

---

🚀 Next Upgrades (Optional)

- Refresh tokens
- Token blacklisting
- Role hierarchy (admin > moderator > user)
- Environment-based secrets
- OAuth (Google/GitHub login)

---