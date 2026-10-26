# Cryptographic Controls & Key Management Standard
**Document ID:** SEC-POL-009  
**Classification:** Internal Confidential  
**Effective Date:** 2026-02-01  

## 1. Purpose & Scope
This policy mandates cryptographic standards to protect customer data, personal information, and proprietary code across storage media and communication channels.

## 2. Data in Transit Protection
- All external HTTP communication must enforce Transport Layer Security (TLS) version 1.3. Legacy protocols (SSLv3, TLS 1.0, TLS 1.1) are permanently disabled.
- Internal service-to-service communication within the Kubernetes cluster must enforce mutual TLS (mTLS) with cryptographically validated certificates.
- Strong cipher suites with Perfect Forward Secrecy (PFS) are mandatory (e.g. ECDHE-ECDSA-AES256-GCM-SHA384).

## 3. Data at Rest Encryption
- All databases, block storage volumes, object stores, and automated backups must be encrypted using AES-256 at rest.
- Production databases containing sensitive financial or personal records must utilize field-level encryption for critical identifiers.
- Full Disk Encryption (BitLocker with TPM 2.0 or FileVault) is enforced across 100% of corporate laptop endpoints.

## 4. Cryptographic Key Lifecycle Management
- Encryption keys must be generated and stored exclusively within FIPS 140-2 Level 3 certified Hardware Security Modules (HSMs) or cloud Key Management Services (KMS).
- Data Encryption Keys (DEKs) are enveloped using Key Encryption Keys (KEKs).
- Master encryption keys must be rotated automatically every 365 days. Key destruction procedures must ensure irrecoverable deletion upon key retirement.
