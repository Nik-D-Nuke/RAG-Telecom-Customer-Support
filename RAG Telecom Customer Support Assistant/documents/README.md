# Vi India Customer Support Knowledge Base

**Purpose:** starter knowledge base for a Retrieval-Augmented Generation (RAG) customer-support assistant.

**Operator scope:** Vodafone Idea (Vi), India  
**Prepared:** 29 November 2026  
**Format:** Markdown (`.md`) — suitable for `DirectoryLoader` with `TextLoader`.

## Files
- `01_service_overview_and_account.md` — account, plans, balance and service basics
- `02_recharge_and_payments.md` — recharge workflow, failed recharge and delayed benefits
- `03_postpaid_billing.md` — bill access, due dates and bill queries
- `04_data_network_troubleshooting.md` — data/call/network troubleshooting
- `05_sim_activation_and_security.md` — activation, lost SIM and PUK guidance
- `06_international_roaming.md` — international roaming activation and precautions
- `07_portability_and_complaints.md` — MNP and complaint escalation
- `08_sources_and_content_policy.md` — source register and safe-answer rules

## Important usage notes
1. This is a **starter KB**, not an official Vi publication. It summarizes selected public Vi and TRAI pages.
2. Product prices, plan benefits, circle-specific availability, coverage, tariffs and policy timelines can change. The assistant should direct users to the live official page/app rather than inventing or assuming current values.
3. Never request or expose OTPs, passwords, full payment-card details, UPI PINs, full Aadhaar numbers, or other authentication secrets.
4. Do not claim to access a customer's account, recharge history, bill, network diagnostics or complaint status. The assistant has no account integration.
5. If an issue needs account-specific investigation, guide the customer to Vi's official support channels.
6. Keep source URLs in the chunks as provenance. Consider adding metadata such as `operator=Vi`, `country=India`, `topic=recharge`, and `source_type=official_faq`.

## Suggested ingestion
Place these `.md` files in your existing document directory and load them with your current `DirectoryLoader` / `TextLoader` pipeline. Rebuild or update the Chroma collection after replacing the old supply-chain documents. Do not mix unrelated supply-chain content into this telecom collection.
