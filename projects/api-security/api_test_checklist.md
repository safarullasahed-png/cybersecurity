# API Security Test Checklist

## Authentication & Authorization
- [ ] Verify token-based access
- [ ] Check role-based permissions
- [ ] Test expired/invalid tokens

## Input Validation
- [ ] Test SQL/NoSQL injection
- [ ] Test XSS / JSON injection
- [ ] Validate input length & type

## Rate Limiting & Abuse
- [ ] Test API rate limits
- [ ] Check throttling / DoS protections

## Logging & Monitoring
- [ ] Log failed attempts
- [ ] Monitor unusual patterns
