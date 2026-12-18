# Destination and Connectivity Naming Standard

## Pattern

```text
<LANDSCAPE>_<BACKEND>_<PROTOCOL>_<PURPOSE>
Example: PRD_S4H_HTTPS_ODATA_SALESORDER
```

Rules: uppercase, no spaces, landscape first so sorting groups production together, purpose last so the business meaning survives a backend rename.

## Mandatory destination properties

| Property | Rule |
|---|---|
| Owner | Named team, not an individual |
| Description | Business process, consuming application, ticket or design reference |
| Authentication | Principal propagation preferred, basic auth requires exception record |
| Proxy type | OnPremise only via Cloud Connector location ID, location ID documented per landscape |
| Change record | Every production destination change linked to a change ticket |

## Lifecycle

- Quarterly review: destinations with no calls in 90 days are candidates for removal.
- Non prod destinations never point at production backends. Checked in review, not trusted.
- Decommissioning a backend includes destination, allowlist and certificate cleanup in the same change.
