# ExampleTel Demo — Telecom Customer Support Knowledge Base

**Purpose:** A fictional, company-neutral demonstration knowledge base for a Retrieval-Augmented Generation (RAG) customer-support assistant.

**Demo provider:** ExampleTel (fictional; not a real telecom operator)  
**Country context:** India  
**Prepared:** 30 November 2026  
**Format:** Markdown (`.md`) — suitable for `DirectoryLoader` with `TextLoader`.

## Files
- `01_service_overview_and_account.md` — account, plans, balance and service basics
- `02_recharge_and_payments.md` — recharge workflow and payment issue handling
- `03_postpaid_billing.md` — bill access, due dates and bill queries
- `04_data_network_troubleshooting.md` — data, call and network troubleshooting
- `05_sim_activation_and_security.md` — activation, lost SIM and security guidance
- `06_international_roaming.md` — roaming concepts, precautions and troubleshooting
- `07_portability_and_complaints.md` — MNP and complaint escalation
- `08_sources_and_content_policy.md` — source register, provenance and safe-answer rules

## Important usage notes
1. **ExampleTel is fictional.** This knowledge base is not an official publication and is not affiliated with any real telecom operator.
2. Most service workflows are generic illustrative content. They must not be presented as the verified policy of a particular operator.
3. The MNP and complaint-redressal sections retain references to public TRAI resources. Those sources may change; verify the latest rules before giving definitive advice.
4. Product prices, plan benefits, availability, coverage, tariffs, roaming rates, refund timelines and operator-specific procedures are intentionally omitted. The assistant should direct users to their actual provider's current official channels.
5. Never request or expose OTPs, passwords, full payment-card details, UPI PINs, PUK codes, full identity numbers or other authentication secrets.
6. Do not claim to access a customer's account, recharge history, bill, network diagnostics or complaint status. The assistant has no account integration.
7. If an issue needs account-specific investigation, guide the customer to their actual telecom provider's verified support channels.

## Suggested ingestion
Place these Markdown files in your existing `documents/` directory and load them with your current `DirectoryLoader` / `TextLoader` pipeline.

After replacing the previous knowledge base, rebuild or clear the existing Chroma collection before ingesting these documents. Otherwise, old Vi-specific chunks may remain in the collection and continue to appear in retrieval results.

## Adapting the demo for a real operator
To demonstrate the same architecture for a real telecom provider, replace the illustrative workflows with that operator's current official documentation. Keep operator-specific prices, support contacts, activation codes and policies tied to their official source URLs and review dates.
