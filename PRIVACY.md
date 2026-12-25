# Privacy Policy — Zero-Telemetry & Local-First Data Residency

**Effective Date:** December 25, 2026  
**Last Updated:** December 25, 2026  
**Publisher:** Geetesh Gupta (independent individual developer)  
**Contact:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)  
**Canonical Policy URL:** `https://github.com/geetesh-gupta/plugins-support/blob/main/PRIVACY.md`

This Privacy Policy covers all currently published plugins released independently by **Geetesh Gupta** on the **JetBrains Marketplace**:

- **ConfigShift Pro**
- **Commit Guardrails**
- **Direnv Vault Pro**
- **SQLFluff Studio Pro**
- **JSON Browser**
- **MongoDB Browser** (listed as `Mongo DB Browser`)

---

## 1. Core Privacy Guarantees

Every published plugin covered by this policy is architected around strict minimization, zero telemetry, and local-first execution:

- **Zero Telemetry & Zero Analytics:** Plugins contain no usage analytics, tracking pixels, advertising identifiers, cookies, fingerprinting, or automated crash/error reporters.
- **Zero Developer Backend Servers:** Geetesh Gupta operates **no external backend servers, no hosted databases, and no proxy services** that receive, inspect, or store customer code, configuration files, credentials, or operational data.
- **Zero Sale or Brokerage of Data:** No personal, workspace, or behavioral data is sold, rented, traded, or shared with advertisers or data brokers.
- **Zero AI/ML Training:** Customer data is never used to train, fine-tune, or evaluate machine-learning or AI models.
- **Secret Redaction Hygiene:** Plugins designed around configuration, environment variables, or pre-commit scanning mask or redact sensitive values by default rather than writing raw secrets to logs or UI notifications.

---

## 2. Summary Data Residency Matrix

| Marketplace | Execution Environment | Data Storage Location | External Egress to Publisher | Publisher Sub-Processors |
| --- | --- | --- | :---: | :---: |
| **JetBrains Marketplace** | Local user workstation (inside JetBrains IDE) | Local filesystem & JetBrains `PasswordSafe` | **None** | None |

---

## 3. Marketplace-Specific Data Handling

### 3.1 JetBrains Marketplace (Offline IDE Plugins)

Applies to **ConfigShift Pro**, **Commit Guardrails**, **Direnv Vault Pro**, **SQLFluff Studio Pro**, **JSON Browser**, and **MongoDB Browser** (listed as `Mongo DB Browser`).

- **Local Execution:** All parsing, file conversion, pre-commit checks, secret/PII scanning, `.envrc` evaluation, SQL linting, and JSON Workbench operations execute exclusively inside your local JetBrains IDE process on your workstation (**air-gap compatible** with zero outbound network calls for ConfigShift Pro, Commit Guardrails, Direnv Vault Pro, SQLFluff Studio Pro, and JSON Browser).
- **User-Configured Database Endpoints (MongoDB Browser):** **MongoDB Browser** communicates **exclusively** with the MongoDB server endpoints you explicitly configure. It sends zero telemetry, zero analytics, and zero data to Geetesh Gupta or any third-party service.
- **Zero Cloud Egress to Publisher:** None of these plugins make outbound network calls to Geetesh Gupta or any third-party telemetry service.
- **Licensing:** Commercial/trial license validation uses JetBrains' built-in offline `LicensingFacade` inside the IDE without sending source code or file contents to the publisher.
- **Credentials:** If a plugin supports optional user-configured endpoints, credentials are stored solely in the IDE's native encrypted **JetBrains `PasswordSafe`** and never exported to plaintext files or publisher infrastructure.
- **Local Logs:** Any diagnostic messages written to `idea.log` avoid printing raw secret values.

---

## 4. Voluntary Support Correspondence

The only personal data Geetesh Gupta ever directly receives is information you **voluntarily** provide when seeking support:

- **Public GitHub Issues:** Issues submitted to `https://github.com/geetesh-gupta/plugins-support/issues` are publicly visible and governed by GitHub's privacy statement. **Do NOT post real API keys, tokens, passwords, customer PII, proprietary source code, or billing details in public GitHub issues.**
- **Private Support Email:** Emails sent to [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) (including sender address, subject, message body, and any attachments you choose to include) are used solely to investigate and resolve your inquiry.

---

## 5. Sub-Processors

Geetesh Gupta operates **zero publisher-managed sub-processors** for runtime plugin data.

Data processed by a plugin touches only:

1. **Your local workstation and JetBrains IDE**, governed by your local environment controls and JetBrains agreement; and
2. **GitHub / Gmail**, solely when you voluntarily open a public issue or email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for support.

---

## 6. Data Retention & Deletion

- **Plugin Runtime Data:** Controlled entirely by you on your local workstation (uninstall the plugin or delete local project files at any time).
- **Support Emails:** Retained only as long as reasonably necessary to resolve the inquiry and maintain support continuity, and **deleted upon request within 30 calendar days** when requested via [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com).
- **Public GitHub Issues:** May be edited or deleted directly by the author via GitHub, or redacted upon request if sensitive information is accidentally posted.

---

## 7. Security & Responsible Disclosure

To report a security vulnerability, accidental data exposure, or privacy concern:

- Email **[geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)** privately (do **not** file a public GitHub issue for unpatched security vulnerabilities).
- Include the affected plugin, version, reproduction steps, and redacted impact notes.
- **Target initial acknowledgement:** within **48 hours**.

---

## 8. Children's Privacy

These developer productivity plugins are not directed to individuals under the age of **16**, and Geetesh Gupta does not knowingly collect personal data from children under 16. If you believe a child has submitted personal data via voluntary support correspondence, contact [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for prompt deletion.

---

## 9. GDPR, CCPA/CPRA & International Privacy Rights

Because published plugins operate locally on your workstation with zero developer-side collection, Geetesh Gupta generally does **not** hold runtime personal data subject to access, rectification, portability, or erasure requests.

For any personal data provided via voluntary support correspondence (such as email), individuals in the EEA, UK, California, and other jurisdictions with applicable privacy laws may exercise rights to **access, correct, export, restrict, object to processing, or delete** their data — and will never face discrimination for doing so — by emailing [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com).

- No personal information is "sold" or "shared" for cross-context behavioral advertising as defined by the CCPA/CPRA.
- Legal basis for processing voluntary support emails under GDPR (where applicable) is **legitimate interest** in responding to your request and/or **performance of a contract** (providing product support).

---

## 10. Changes to This Policy

Updates to this Privacy Policy are tracked publicly via Git commit history in this repository (`https://github.com/geetesh-gupta/plugins-support/commits/main/PRIVACY.md`). Material changes will update the **Last Updated** date at the top of this document. Continued use of a plugin after an updated policy is published constitutes acknowledgement of the revised policy.
