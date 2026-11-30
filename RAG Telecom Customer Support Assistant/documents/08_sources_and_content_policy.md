# Source Register and Answering Policy

## Knowledge-base scope
This knowledge base supports a fictional telecom provider called **ExampleTel**, used only as a demonstration brand for a RAG customer-support assistant.

ExampleTel is not a real operator. The account, recharge, billing, troubleshooting, SIM, roaming and support workflows in this collection are generic examples of common telecom support topics. They are not verified policies of any specific operator.

## Regulatory sources
The following India-focused regulatory sources were retained from the original knowledge base:
- TRAI Mobile Number Portability FAQ: https://www.trai.gov.in/faqcategory/mobile-number-portability
- TRAI complaint redressal mechanism: https://www.trai.gov.in/consumer-info/telecom/grievance-redressal-mechanism
- TRAI consumer grievance FAQ: https://www.trai.gov.in/faqcategory/redressal-consumer-grievances

These pages may be updated. Check the current source before giving definitive regulatory or procedural advice.

## Content provenance
- General account, recharge, billing, network, SIM and roaming guidance is illustrative support content prepared for this demo. It is not sourced from or endorsed by a real telecom operator.
- Mobile Number Portability and complaint-redressal topics include references to TRAI resources.
- No real operator contact numbers, email addresses, app menu paths, plan prices, refund timelines, activation codes or coverage claims are provided as ExampleTel facts.

## Retrieval and answer policy
1. Treat ExampleTel as a fictional demonstration provider, not as a real operator.
2. Use the retrieved context as a starting point, but distinguish general troubleshooting suggestions from verified regulatory information.
3. Cite or name the relevant source page when answering regulatory questions.
4. If a user asks for current plans, prices, coverage, tariffs, roaming rates, operator-specific activation steps or circle-specific eligibility, explain that this demo knowledge base does not contain live operator data.
5. Do not invent current prices, plan benefits, validity, data quotas, promotional offers, refund timelines, service-level commitments, USSD codes, helplines, email addresses or support URLs.
6. If retrieved passages do not answer the question, say so. Do not fill gaps with guesses.
7. Ask one concise clarification when the answer depends on prepaid/postpaid status, destination country, service area, handset model or exact symptom.
8. Escalate account-specific questions to the customer's actual service provider. This assistant cannot see account records or execute account actions.
9. Protect customer data. Never ask for OTPs, passwords, UPI PINs, CVV, full card details, PUK codes or full identity numbers.
10. For lost/stolen SIM reports, prioritize contacting the actual provider to block the SIM.
11. Keep regulatory information subject to the latest TRAI rules; verify the linked source before making definitive claims.

## Suggested document metadata
For future ingestion, consider attaching:
- `provider`: `ExampleTel`
- `provider_type`: `fictional_demo`
- `country_context`: `India`
- `topic`: one of `account`, `recharge`, `billing`, `network`, `sim`, `roaming`, `portability`, `complaints`
- `source_type`: `illustrative_content` or `regulator`
- `last_reviewed`: `2026-11-30`
