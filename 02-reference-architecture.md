# Hybrid Connectivity Reference Architecture: BTP to On Premise SAP

## Architecture

```mermaid
flowchart LR
    User[Business user] --> IAS[SAP IAS<br/>SAML / OIDC federation]
    IAS --> App[BTP application / Fiori / Integration Suite]
    App --> Dest[Destination service<br/>OAuth2SAMLBearerAssertion]
    Dest --> Conn[Connectivity Service]
    Conn -->|TLS tunnel, outbound initiated| SCC1[Cloud Connector<br/>primary]
    Conn -->|HA shadow| SCC2[Cloud Connector<br/>shadow]
    SCC1 -->|Allowlisted host:port and resources only| S4[S/4HANA / ECC<br/>ABAP backend]
    SCC2 --> S4
    IPS[SAP IPS] --> IAS
    IPS --> S4
    cTMS[cTMS transport lanes] --> App
```

## Flow: principal propagation

1. User authenticates at IAS, federated with the corporate IdP where required.
2. BTP application obtains a SAML assertion for the user.
3. Destination of type OAuth2SAMLBearerAssertion exchanges it for a backend token.
4. Cloud Connector forwards the request with the propagated identity.
5. Backend performs its own authorization check. BTP never becomes a back door around backend roles.

## Security controls

| Layer | Control |
|---|---|
| Network | Outbound only tunnel, no inbound ports opened, Cloud Connector in DMZ or restricted segment per customer policy |
| Resource access | Explicit allowlist of virtual host, port and URL paths. Wildcards require architecture approval |
| Identity | Principal propagation, least privilege technical users only where propagation is not possible, documented exception |
| Certificates | System certificate and CA chain managed with expiry alerting at 60, 30 and 7 days, renewal runbook tested in non prod |
| Secrets | Destination credentials in BTP credential store, rotation owner named per destination |
| Audit | Cloud Connector audit log, destination change log, IAS authentication log reviewed in operations cadence |
| Change | cTMS lanes Dev to QA to Prod, destination changes treated as production change, not configuration tinkering |

## High availability and failure modes

| Failure | Behaviour | Operational response |
|---|---|---|
| Primary Cloud Connector down | Shadow takes over tunnel | Alert on HA state change, investigate before next failure, never run single node silently |
| Certificate expired | Tunnel or principal propagation fails closed | Expiry alerts plus renewal rehearsal, emergency renewal runbook |
| Backend system unavailable | Destination health fails, messages queue in Integration Suite | Retry policy with backoff, dead letter handling, business visible error queue |
| IAS federation issue | Login fails, existing sessions unaffected | IdP status check, break glass admin procedure documented and access logged |
| Allowlist too narrow after release | New OData service returns 403 from Cloud Connector | Release checklist includes resource mapping review, error distinguished from backend authorization error |

## Troubleshooting order (fastest path first)

1. Is the tunnel connected and is HA healthy?
2. Does the destination check succeed from the subaccount?
3. Is the resource allowlisted exactly as called, including path?
4. Is principal propagation producing the expected backend user?
5. Only then debug the application or iFlow.

This order matters. Most "integration failures" in hybrid landscapes are connectivity, certificate or identity issues wearing an application costume.
