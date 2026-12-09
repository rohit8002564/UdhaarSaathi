# UdhaarSaathi 🇮🇳
## Your Voice. Your Hisab. Your Trust.

**A simple digital Udhaar Ledger for India's neighbourhood shops — designed to grow into a voice-first assistant.**

**Hackathon:** Build for Bharat 2026  
**Organized by:** Scaler × Wispr Flow  
**Theme:** Livelihoods & Small Business  
**Builder:** Rohit Kumar

---

## 1. The Problem

### Credit is common. Tracking it is still manual.

In many neighbourhood shops across India, customers purchase products on credit (Udhaar) and pay later.

Small shopkeepers often maintain these transactions in notebooks or rely on memory. As customer numbers and transactions increase, maintaining accurate records becomes difficult.

Three common challenges:

- **Missed Entries:** A credit sale or repayment may not get recorded on time.
- **Unclear Balances:** Shopkeepers and customers may disagree about the outstanding amount.
- **Time-Consuming Checks:** Finding a customer's previous transactions can require searching through multiple notebook pages.

**Target Users:** Independent kirana owners and neighbourhood retailers who regularly provide informal credit to customers.

---

## 2. The Solution

### A lightweight digital ledger built around shopkeeper workflows.

UdhaarSaathi is a simple digital record-keeping application that helps shopkeepers manage customer credit and repayments.

It focuses on three essential activities:

**1. Record Udhaar**

Enter the customer's name and amount to record a credit transaction.

**2. Record Repayment**

Record money received from a customer against their outstanding balance.

**3. Check Customer Ledger**

View total credit, repayments, outstanding balances, and individual transaction histories.

**Product Principle:** Keep everyday record-keeping quick, simple, and understandable, while gradually introducing voice interaction to reduce typing.

---

## 3. What Is Built

### A working foundation with a voice-first direction.

The current prototype includes:

- Streamlit-based user interface.
- Customer credit transaction entry.
- Customer repayment recording.
- Business overview dashboard.
- Total outstanding balance calculation.
- Daily credit and repayment summaries.
- Customer-wise account summaries.
- Individual customer transaction history.
- SQLite database for persistent storage.

### Voice-First Vision

The intended interaction is a natural Hindi/Hinglish voice command.

**Example:**

"Ramesh ne 500 rupaye ka udhaar liya."

The planned workflow:

1. Shopkeeper speaks naturally.
2. The system interprets the customer name and amount.
3. The transaction details are displayed for review.
4. Shopkeeper confirms the details.
5. The transaction is saved after confirmation.

**Current Status:** The core digital ledger is implemented. Voice integration is under development and is not represented as a fully verified feature of the prototype.

---

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| Database | SQLite |
| Speech Recognition | Sarvam AI (voice integration) |
| Containerization | Docker |
| Version Control | Git & GitHub |
| Automation | GitHub Actions |

---

## 5. Market & Dependencies

### Start focused. Expand through real shopkeeper feedback.

**Initial Target Segment:**

Owner-operated kirana shops and neighbourhood retailers that regularly provide informal customer credit.

Rather than assuming a national market size, the opportunity will be evaluated through local pilot observations.

Key measurements:

- Number of eligible shops in a selected locality.
- Percentage of shops that provide customer credit.
- Weekly credit and repayment transactions.
- Shopkeeper willingness to adopt and pay for a digital ledger.

### Key Dependencies and Risks

| Dependency | Risk | Mitigation |
|---|---|---|
| Speech Recognition | Hindi/Hinglish accents and noisy shops may affect accuracy. | Real-user testing, correction, and typed fallback. |
| AI / Language API | Availability, latency, pricing, and API changes. | Modular provider integration and usage monitoring. |
| Internet & Device | Connectivity interruptions. | Keep the core ledger lightweight; explore offline support. |
| Data Privacy | Customer names and balances are sensitive records. | Protect credentials, restrict access, and plan secure backups. |

---

## 6. Launch Plan

### Learn locally. Earn trust. Expand carefully.

**Phase 1 – Validate**

Work with 10–20 local shopkeepers over a two-week pilot. Observe how they record credit and repayments and collect feedback on speed, clarity, and trust.

**Phase 2 – Improve**

Measure transaction completion, correction rates, and time per entry. Improve customer lookup, confirmation, backups, and usability.

**Phase 3 – Local Rollout**

Demonstrate the application through local retailer networks, referrals, and short in-person onboarding sessions.

Start with Hindi/Hinglish and validate additional regional languages through user feedback.

### Pilot Success Measures

- 10–20 shopkeepers engaged in a two-week pilot.
- At least 90% of recorded transactions confirmed by the shopkeeper.
- Typical transaction entry completed in under 10 seconds.
- At least 80% of pilot shopkeepers able to use the core workflow without assistance.

*These are proposed pilot targets, not measured results.*

---

## 7. Future Roadmap

- Improve Hindi/Hinglish voice recognition.
- Introduce transaction confirmation before saving voice entries.
- Improve customer search and account management.
- Explore offline-friendly functionality.
- Introduce secure backup and data protection.
- Validate support for additional Indian regional languages.

---

## 8. Project Links

- **GitHub Repository:** https://github.com/rohit8002564/UdhaarSaathi
- **Live Application:** https://udhaarsaathi-sadgqfhzdvpufvb6whdtyp.streamlit.app/
- **Project Demonstration:** https://www.youtube.com/watch?v=N81jsQvqYAA

*Note: The live application's voice functionality requires a valid Sarvam AI API key and depends on service availability.*

---

## 9. Vision

To make reliable digital record-keeping practical for India's small businesses, with voice as the simplest way to interact.

**UdhaarSaathi — Your Voice. Your Hisab. Your Trust.**

Built with ❤️ by **Rohit Kumar**

*Build for Bharat 2026 | Scaler × Wispr Flow Hackathon*
