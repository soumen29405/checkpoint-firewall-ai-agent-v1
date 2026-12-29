# Check Point Firewall AI Agent V1
Experimental Python read-only gateway inventory assistant for Check Point Management API. Default synthetic data; explicit live mode logs in, calls show-gateways-and-servers, and attempts logout. No LLM, writes, policy inspection, autonomous decisions, or remediation. The API uses POST even for read operations. Use a dedicated least-privilege account and an authorized lab. TLS verification is enabled and redirects disabled. Never commit credentials. Live compatibility and permissions are unverified. Inventory is bounded to 1000 objects and may be incomplete. No retries, persistent audit logs, or production guarantees.

## Offline
```bash
python agent.py
python -m unittest discover -s tests
```
Python 3.9+, standard library only.
## Live lab
Set CHECKPOINT_URL (HTTPS management origin), CHECKPOINT_USER and CHECKPOINT_PASSWORD in a secure environment; then run `python agent.py --live --domain "YourDomain"` (omit domain for applicable single-domain environments). Do not use production credentials in untrusted environments.
