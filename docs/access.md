# Employee access

## First sign-in

In the local project folder run `setup-admin.cmd` once. The console asks for your name, work email and a 15–256 character passphrase with hidden input. It only creates an admin when the selected SQLite database contains no accounts. Each CRM_DB has its own team. Use the same CRM_DB when running setup and the services. There are no default credentials, public registration or password recovery emails.

Open the dashboard and sign in. Create a second trusted admin if you need recovery for the first account. With only one admin, a lost passphrase requires local database administration. Neither admin can edit their own role or active state. Use My profile → Account settings to change your own password. Signing out clears the Streamlit session. A new tab or browser reload can require a new login.

## Permissions

| Capability | Admin | Sales Manager | Sales Executive | Analyst |
|---|---|---|---|---|
| Overview | All | All | Assigned | Aggregate |
| Simulator | Yes | Yes | Own or new | No |
| Lead management and human review | All | All | Assigned | No |
| AI analysis and pipeline | All | All | Assigned | Aggregate only |
| Activity | All | All | Own actions | No |
| Evaluation lab | Yes | Yes | No | Yes |
| Error queue | Retry | Read | No | No |
| Assign leads and export contacts | Yes | Yes | No | No |
| User management, settings and webhook keys | Yes | No | No | No |

Admin creates accounts in User management → New account. Give the employee their temporary passphrase through a private channel. They must set a new passphrase and sign in again. Password resets also require replacement. Saving access changes revokes all sessions for that employee. Deactivation and switching to Analyst release assignments. Assign or reassign existing leads in Lead management → Assignment and resolution. Account IDs control access. Legacy free-text owner names grant no permissions until explicitly assigned. Executives automatically own new simulated leads and cannot submit against another employee's identifiers.

## Sessions and integrations

The server stores Argon2id password hashes, SHA-256 digests of random session and integration keys, and timestamped audit records. Five failed attempts per email in 15 minutes pause login for that email. A global ceiling of 100 failures in the same window protects this local pilot. Sessions expire after 30 minutes without a dashboard interaction or eight hours total. A browser timer checks every 30 seconds without renewing sessions. Server checks apply at each action even if a background tab pauses its timer.

User management → Webhook creates or rotates a bearer key shown once. Only give it to a trusted sender. POST /webhook accepts leads and returns an acknowledgement. The key does not grant dashboard access. Public /health and /docs remain available on loopback. Do not put tokens in URLs or source files.

This is a local synthetic pilot. Someone with file access can bypass the application and read or edit SQLite, the Python code and the settings file. Protect the Windows account, keep the services on loopback, and restrict exports and backups. Before company deployment add managed identity with MFA, TLS, storage safeguards, centralized logging and an independent security review.
