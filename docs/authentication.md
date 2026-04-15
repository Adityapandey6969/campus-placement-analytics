# Authentication and Authorization

## Overview

The platform uses JWT-based authentication and role-based access control. This is appropriate because the system has multiple user types with different privileges and requires stateless API access from the frontend.

## Authentication Goals

- Secure login and registration
- Stateless access control for APIs
- Role-aware authorization
- Session continuity using refresh tokens
- Password reset and account recovery support

## User Identity Model

Every user is stored in the `users` table with:

- Unique email
- Password hash
- Role
- Account timestamps

Roles:

- `student`
- `placement_officer`
- `admin`
- `company`

## JWT Strategy

### Access Token

- Short-lived
- Sent in `Authorization: Bearer <token>`
- Used for most API requests
- Contains user ID, role, and token expiry

### Refresh Token

- Longer-lived
- Used to obtain new access tokens
- Should be stored securely, ideally HTTP-only cookie in production
- Can be rotated to reduce replay risk

## Authentication Flow

### Registration

1. User submits email, password, and role-specific metadata.
2. Backend validates payload and uniqueness.
3. Password is hashed using bcrypt.
4. User record is created.
5. Optional linked profile record is created, such as `students`.
6. Tokens are issued.

### Login

1. User submits email and password.
2. Backend fetches user by email.
3. Password hash is verified.
4. Access token and refresh token are issued.
5. Login timestamp is updated.

### Refresh

1. Client sends refresh token.
2. Backend validates token integrity and status.
3. New access token is generated.
4. Optional refresh rotation occurs.

### Logout

Two common designs:

- Client-only logout by deleting tokens
- Server-assisted logout by invalidating refresh token or session record

The safer production approach is to track refresh tokens in a persistence layer and revoke them on logout.

## Authorization Model

Authorization is enforced after authentication using RBAC middleware.

Examples:

- Students can only view or update their own profile and applications
- Placement officers can manage student placement workflows
- Admins can manage users and system settings
- Company users can view only approved aggregated data and their own job postings

## Recommended Middleware Design

### Authentication Middleware

Responsibilities:

- Read token from header
- Verify signature
- Check expiry
- Attach user identity to request context

### Authorization Middleware

Responsibilities:

- Check user role against allowed roles
- Apply fine-grained ownership rules
- Deny unauthorized access with clear status codes

## Password Management

Recommendations:

- Hash passwords with bcrypt
- Enforce password complexity rules
- Never store raw passwords
- Rate limit login attempts
- Support password reset with secure single-use tokens

## Forgot Password Flow

1. User requests password reset.
2. Backend generates a time-bound reset token.
3. Reset link is sent via email.
4. User submits new password with token.
5. Backend validates token and updates hash.

## Security Best Practices

- Use HTTPS in all non-local environments
- Keep JWT expiry short
- Rotate refresh tokens
- Validate every request server-side
- Sanitize inputs
- Log auth-sensitive events
- Avoid exposing role escalation paths

## Interview Talking Points

- JWT is chosen because it supports stateless APIs and React frontend integration well.
- RBAC is necessary because platform access differs significantly by role.
- Refresh tokens improve user experience while access tokens remain short-lived for security.
- Password hashing with bcrypt protects credentials even if the database is compromised.
