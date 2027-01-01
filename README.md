# MalekFlow (real-estate-crm)

A real estate management project built with Django, focused on managing properties, clients, visits, and agent collaboration.

## About This Project

The main idea is to build a CRM where real estate agents can manage their daily work in one place. Instead of using scattered notes and spreadsheets, they can track properties, customers, scheduled visits, and even collaborate with other agents.

The frontend design is ready, and I am currently working on the backend with Django.

## Tech Stack

- **Backend:** Python, Django
- **Database:** PostgreSQL
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **DevOps:** Docker, Docker Compose

---

# Challenges I Faced and Solved

Building this project wasn't just about writing code. I ran into several real-world problems that took time to solve. Here are the main ones:

### 1. Setting Up a Custom User Model with Phone Number
Since agents log in with their phone number, I created a custom `User` model and set `AUTH_USER_MODEL` in settings. This caused the classic `Reverse accessor clashes` error because the custom user model conflicted with Django's default `auth.User` groups and permissions. I fixed it by removing the default `User` from the migrations and pointing `AUTH_USER_MODEL` to `accounts.User` before running any migrations.

### 2. Serving Static Files in Docker with Django
When I ran the project with `docker-compose`, the login page loaded but CSS and JS files returned `404`. The issue was that the `staticfile` directory was not mounted correctly inside the container, and `STATICFILES_DIRS` was not set. I fixed it by adding `BASE_DIR / 'staticfile'` to `STATICFILES_DIRS` and ensuring the volume mapping in `docker-compose.yml` included the entire `core` folder.

### 3. JWT Authentication with Cookies and Django Middleware
I decided to use JWT for the API instead of session authentication. I stored the tokens in HttpOnly cookies for security, but then Django's `LoginRequiredMixin` could not recognize the logged-in user because it relies on `request.user` set by the session middleware. I created a custom `JWTAuthenticationMiddleware` that reads the access token from the cookie and sets `request.user` before the view runs. This made both the DRF API views and the regular Django HTML views work with the same JWT cookie.

### 4. Separate Registration Flow After OTP
After OTP verification, new agents needed to complete their profile (first name, last name, national ID, license number) before accessing the dashboard. I added a check in the `VerifyOTPView` to see if the profile was complete, and returned a `redirect_to` field in the response. The frontend then redirected new users to `/accounts/register/` and returning users to `/`. I also had to keep the phone number in `sessionStorage` so the registration page could send it along with the profile data to the API.

### 5. API Authentication with JWT Cookies
When I connected the dashboard to the API using `fetch`, I got a `401 Unauthorized` error even though I was logged in. The problem was that DRF's default JWT authentication only reads the token from the `Authorization` header, not from cookies. Since I stored tokens in HttpOnly cookies for security, I created a custom authentication class (`CustomJWTAuthentication`) that reads the token from the `access_token` cookie. I also added a middleware (`JWTAuthenticationMiddleware`) to populate `request.user` for regular Django views. After creating the `authenticate.py` file and updating `DEFAULT_AUTHENTICATION_CLASSES` in settings, the API calls worked.

### 6. 401 Unauthorized on Public OTP Endpoints
After setting up JWT authentication with cookies, the OTP request endpoint suddenly returned `401 Unauthorized` even though it had `permission_classes = [AllowAny]`. The problem was that DRF was still running `CustomJWTAuthentication` on the request, and when no token was present in the cookie, it returned `None`, which caused DRF to reject the request as unauthenticated before checking the permissions. I fixed it by adding `authentication_classes = []` to the public views (`RequestOTPView`, `VerifyOTPView`, `DemoOTPView`, `CompleteProfileView`) so DRF skips authentication entirely for those endpoints.

### 7. Customer Dropdown Showing Property Data in Visit Form
When I built the visit form with two searchable dropdowns (customer and property), the customer dropdown kept showing "Customer #5" instead of the actual customer name. The API response was correct and contained `first_name` and `last_name`, but the dropdown was rendering property objects instead. The problem was that `customerDropdown.setItems()` was being called twice — once with customers and once with properties — and the second call overwrote the first. I fixed it by adding a `locked` flag inside `setupDropdown` so each dropdown only accepts `setItems` once, and added a fallback to show `Customer #id` when the name is empty.

### 8. Complete Profile Failing with 400 After OTP
When I tried to create a new account, the register page returned `400 Bad Request` on `/accounts/api/v1/profile/complete/`. The view required `phone_number` in the request body, but `register.js` was reading it from `sessionStorage`, which was empty after `verify.js` cleared it. Instead of relying on the client, I updated `CompleteProfileView` to read the user from the JWT cookie first (using the access token set during OTP verify) and fall back to `phone_number` from the body only if needed. This removed the need to pass `phone_number` from the frontend at all.

---

## Tests

Automated tests are being added for each app. Below is the list of tests written so far.

### Run Tests

```bash
docker compose exec backend sh -c "python3 manage.py test"
```

### Accounts App Tests

```text
Models (User, Profile, OTP)
- create user with phone number
- raise error when phone number is empty
- phone number is unique
- create superuser
- user __str__ returns phone number
- profile is created automatically after user creation
- profile default role is agent
- profile __str__ returns phone and full name
- OTP.generate_code creates a 6-digit code
- OTP.generate_code deletes previous unused codes
- OTP __str__ returns phone and code

OTP Request API
- request OTP with valid phone number
- request OTP with invalid phone number
- request OTP without phone number

OTP Verify API
- verify OTP creates user and sets JWT cookies
- verify OTP marks code as used
- verify with wrong code
- verify with expired OTP
- verify returns redirect to register for new users

Complete Profile API
- complete profile with valid data
- complete profile with unknown phone number

Profile API
- get profile
- update profile
- profile requires authentication

Accounts HTML Views
- login page loads
- verify page loads
- register page loads
- settings page loads for logged in user

Logout API
- logout clears cookies
- logout without auth

Delete Account API
- delete account
- delete account requires authentication

Accounts HTML Views (continued)
- logout redirect
```

### Properties App Tests

```text
Models (Property, PropertyImage)
- create property
- property defaults
- property image __str__

Property API
- list only own properties
- create property
- search filter
- deal type filter
- property requires authentication
```

### Customers App Tests

```text
Models (Customer)
- create customer
- customer defaults

Customer API
- list only own customers
- create customer
- search filter
- customer type filter
- status filter
- customer requires authentication
```

### Visits App Tests

```text
Models (Visit)
- create visit

Visit API
- list only own visits
- create visit
- search filter
- status filter
- visit requires authentication
```

### Cooperation App Tests

```text
Models (CooperationRequest)
- create cooperation
- cooperation owner is nullable

Cooperation API
- list all cooperations
- create cooperation
- search filter
- status filter
- cooperation requires authentication
```

### Reports App Tests

```text
Report Stats API
- stats returns correct counts
- stats only returns own data
- stats requires authentication
```

## Current Status

The frontend is complete. I am now working on connecting it to Django, creating the database models, and building the authentication system. This is an ongoing project and I will update this file as I make progress.
