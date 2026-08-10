# Customer Claims Processing Guide

## Overview

This document describes the end-to-end process for handling customer insurance claims at Meridian Insurance Group. The claims processing workflow ensures that all customer claims are evaluated, validated, and resolved according to regulatory requirements and internal service level agreements.

## Purpose

The Customer Claims Processing procedure governs how Meridian Insurance Group receives, evaluates, and settles insurance claims from policyholders. This procedure applies to all lines of business including motor, property, liability, and health insurance.

## Systems Involved

The claims processing workflow relies on the following enterprise systems:

- **Claims Management System (CMS)** — Central system for claim registration, tracking, and resolution. Hosted on Azure. API endpoint: `https://api.meridian.internal/claims/v2`
- **Customer Verification API** — REST API for verifying customer identity and policy status. Endpoint: `https://api.meridian.internal/verify/v1`
- **Document Management System (DMS)** — Stores all claim-related documents including photos, reports, and correspondence
- **Payment Gateway** — Processes claim payouts via direct bank transfer or cheque
- **Fraud Detection Engine** — ML-based system that scores each claim for fraud risk (0.0–1.0)

## Process Steps

### Step 1: Claim Registration

The customer submits a claim through one of the following channels:
- Online portal (self-service)
- Call centre (agent-assisted)
- Mobile application
- Branch office (walk-in)

The claim is registered in the Claims Management System with a unique Claim Reference Number (CRN). The CMS generates the CRN in the format: `CLM-YYYY-NNNNNN`.

### Step 2: Initial Assessment

Within 24 hours of registration, an assessor reviews the claim:
1. Verify the customer's identity using the Customer Verification API
2. Confirm the policy is active and covers the claimed event
3. Check the claim amount against the policy limit
4. Run the claim through the Fraud Detection Engine

If the fraud score exceeds 0.7, the claim is escalated to the Special Investigations Unit (SIU).

### Step 3: Documentation Review

The assessor reviews all supporting documentation:
- Incident report
- Police report (where applicable)
- Medical reports (for health/injury claims)
- Photographs of damage
- Witness statements
- Repair estimates

All documents are stored in the Document Management System and linked to the claim via the CRN.

### Step 4: Claim Evaluation

A senior claims evaluator determines the settlement amount based on:
- Policy terms and conditions
- Coverage limits and deductibles
- Market value assessments
- Third-party liability assessments
- Applicable regulations

### Step 5: Approval and Settlement

| Settlement Amount | Approval Authority |
|---|---|
| Under $10,000 | Claims Assessor |
| $10,000 – $50,000 | Senior Claims Manager |
| $50,000 – $200,000 | Claims Director |
| Over $200,000 | Board Claims Committee |

Once approved, the Payment Gateway processes the settlement. Payment is made within 5 business days of approval.

### Step 6: Closure and Archival

After settlement:
1. The claim status is updated to "Closed" in CMS
2. All documents are archived in DMS with a 7-year retention period
3. Customer satisfaction survey is sent via email
4. The claim data feeds into the actuarial dataset for premium recalculation

## Key Metrics

- **Average Claim Resolution Time**: Target ≤ 15 business days
- **First Contact Resolution Rate**: Target ≥ 85%
- **Claims Leakage Ratio**: Target ≤ 3%
- **Customer Satisfaction Score (CSAT)**: Target ≥ 4.2/5.0
- **Fraud Detection Rate**: Measured monthly, no explicit target

## Dependencies

- Claims Management System must be available 99.9% of the time
- Customer Verification API has a rate limit of 1000 requests/minute
- Fraud Detection Engine depends on the ML model retrained quarterly
- Payment Gateway depends on banking partner API availability
- Document Management System has a storage SLA of 99.95%

## Escalation Path

1. Claims Assessor
2. Senior Claims Manager
3. Claims Director
4. Chief Operations Officer
5. Board Claims Committee

## Regulatory Requirements

- All claims must comply with the Insurance Regulatory Authority (IRA) guidelines
- Personal data handling must comply with GDPR and local data protection laws
- Financial records must be retained for a minimum of 7 years
- Anti-money laundering (AML) checks are mandatory for settlements exceeding $25,000

## Revision History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2024-01-15 | Sarah Mitchell | Initial document |
| 1.1 | 2024-06-20 | James Chen | Added fraud detection workflow |
| 1.2 | 2025-02-10 | Sarah Mitchell | Updated approval thresholds |
| 1.3 | 2025-09-01 | Operations Team | Added metrics section |

## Contact

For questions about this procedure, contact:
- Claims Operations: claims-ops@meridian-insurance.com
- IT Support: it-helpdesk@meridian-insurance.com
