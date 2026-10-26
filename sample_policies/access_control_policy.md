# Enterprise Access Control & Identity Security Standard
**Document ID:** SEC-POL-004  
**Classification:** Internal Confidential  
**Effective Date:** 2026-01-15  

## 1. Purpose & Scope
This policy defines mandatory requirements for logical access control, user authentication, and privileged credential management across all production environments, cloud accounts, and internal networks.

## 2. Authentication Standard
- All employees and contractors must authenticate using centralized Single Sign-On (SSO) integrated with Multi-Factor Authentication (MFA).
- Acceptable second-factor methods are hardware security keys (FIDO2 / WebAuthn) or time-based one-time password (TOTP) authenticators. SMS and voice call verification are prohibited.
- Passwords must be at least 16 characters in length and checked automatically against known breach databases.

## 3. Access Provisioning & Least Privilege (RBAC)
- Access permissions are granted strictly according to the principles of least privilege and separation of duties.
- Default access is deny-all. Role-Based Access Control (RBAC) profiles determine access entitlements based on job function.
- Temporary elevated access (Just-in-Time access) must be requested through automated ticketing with documented business rationale and expires automatically after 8 hours.

## 4. Privileged Access Management (PAM)
- Direct SSH or RDP access to production hosts is disabled. All administrative sessions must traverse a hardened Privileged Access Management (PAM) bastion host.
- Interactive root logins are prohibited; sudo commands are logged and piped to the central SIEM.
- Privileged account access lists are reviewed and formally recertified by department heads on a quarterly basis.

## 5. Deprovisioning & Revocation
- Automated HR webhooks trigger account suspension immediately upon notice of employee termination.
- All corporate credentials, active OAuth tokens, and VPN certificates are revoked within 1 hour of separation.
