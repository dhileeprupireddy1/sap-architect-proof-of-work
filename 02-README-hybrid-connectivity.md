# 02. Secure Hybrid Connectivity Reference Architecture

**CV result supported:** Secure communication and data synchronization between on premise SAP and cloud services across connected systems.

**Stack:** SAP Cloud Connector (HA pair), SAP BTP Connectivity Service, destinations, SAP Cloud Identity Services (IAS/IPS), principal propagation, SAP Integration Suite, API Management, Cloud Transport Management (cTMS).

## What is here

- `02-reference-architecture.md`: components, flows, security controls, failure modes
- `02-connectivity-checklist.csv`: build and go live checklist with evidence column
- `02-destination-naming-standard.md`: naming, ownership and lifecycle rules

## Design intent

BTP services reach on premise SAP through an outbound only, allowlisted tunnel. No inbound firewall opening into the corporate network, no broad network access, identity propagated end to end so authorizations are checked in the backend system where they belong.
