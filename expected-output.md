---
type: procedure
title: "Customer Claims Processing Guide"
description: "End-to-end process for handling customer insurance claims at Meridian Insurance Group, covering registration, assessment, evaluation, settlement, and closure."
status: active
generated:
  by: "okf-converter/dify"
  at: "2026-08-10T09:30:00Z"
tags:
  - claims
  - insurance
  - operations
  - procedure
sources:
  - "Customer Claims Processing Guide"
---

# Customer Claims Processing Guide

## Purpose

The Customer Claims Processing procedure governs how Meridian Insurance Group receives, evaluates, and settles insurance claims from policyholders. This procedure applies to all lines of business including motor, property, liability, and health insurance.

## Process

### Claim Registration

The customer submits a claim through one of the following channels: online portal, call centre, mobile application, or branch office. The claim is registered in the Claims Management System with a unique Claim Reference Number (CRN) in the format CLM-YYYY-NNNNNN.

### Initial Assessment

Within 24 hours of registration, an assessor reviews the claim by verifying customer identity using the Customer Verification API, confirming the policy is active and covers the claimed event, checking the claim amount against the policy limit, and running the claim through the Fraud Detection Engine. If the fraud score exceeds 0.7, the claim is escalated to the Special Investigations Unit (SIU).

### Documentation Review

The assessor reviews all supporting documentation including incident reports, police reports, medical reports, photographs, witness statements, and repair estimates. All documents are stored in the Document Management System and linked to the claim via the CRN.

### Claim Evaluation

A senior claims evaluator determines the settlement amount based on policy terms and conditions, coverage limits and deductibles, market value assessments, third-party liability assessments, and applicable regulations.

### Approval and Settlement

Settlement amounts under $10,000 are approved by the Claims Assessor, $10,000–$50,000 by the Senior Claims Manager, $50,000–$200,000 by the Claims Director, and over $200,000 by the Board Claims Committee. The Payment Gateway processes settlement within 5 business days of approval.

### Closure and Archival

After settlement, the claim status is updated to Closed in CMS, documents are archived in DMS with a 7-year retention period, a customer satisfaction survey is sent, and claim data feeds into the actuarial dataset.

## Dependencies

- [Claims Management System](../systems/claims_management_system.md)
- [Customer Verification API](../apis/customer_verification_api.md)
- [Document Management System](../systems/document_management_system.md)
- [Payment Gateway](../systems/payment_gateway.md)
- [Fraud Detection Engine](../systems/fraud_detection_engine.md)

## Relationships

- **Customer Claims Processing** depends_on **Claims Management System**
- **Customer Claims Processing** uses **Customer Verification API**
- **Customer Claims Processing** uses **Document Management System**
- **Customer Claims Processing** uses **Payment Gateway**
- **Customer Claims Processing** uses **Fraud Detection Engine**
- **Customer Claims Processing** escalates_to **Special Investigations Unit**
- **Claims Management System** calls **Customer Verification API**
- **Fraud Detection Engine** feeds **Claims Management System**

## Source

- Original document: Customer Claims Processing Guide
