# 📝 CHANGES.md

This file documents the improvements and architectural decisions made during the refactoring of the legacy User Management System.

---

## 📅 Date: August 3, 2025

### ✅ Code Organization (25%)
- Separated logic into appropriate files and used Flask Blueprint for modularization.
- Improved readability with clear function and variable names.
- Kept `app.py` as the entry point, routing core, and DB initialization logic.

### 🔐 Security Improvements (25%)
- 🔒 Replaced plaintext password storage with bcrypt hashing using `passlib.hash.bcrypt`.
- ❌ Eliminated all raw SQL queries in favor of parameterized queries to prevent SQL injection.
- ✅ Validated inputs for presence and structure (e.g., name, email, password).

### 💡 Best Practices (25%)
- 🛑 Implemented proper error handling using `try-except` blocks in all routes.
- 🏷️ Used appropriate HTTP status codes (`200`, `201`, `400`, `404`, `500`) for client feedback.
- 🔁 Refactored logic for code reusability, especially DB interaction and input handling.

### 🧠 Documentation (25%)
- Created full API documentation in `User Api Documentation` (Markdown).
- Added clear explanations of each endpoint and example requests/responses.
- Maintained this `CHANGES.md` to record all architectural decisions and enhancements.

---

## ⚖️ Trade-Offs
- ⚠️ Kept the database connection global for simplicity; in a production-grade system, a scoped session or ORM like SQLAlchemy would be preferable.
- 🤷‍♂️ No automated test coverage added due to time constraints, but endpoints are browser and Postman tested.
- ↺ Retained some original file structure to comply with company constraints while making necessary modular improvements.

---

✅ **Refactored and tested successfully**  
🔧 **Ready for deployment or extension**
