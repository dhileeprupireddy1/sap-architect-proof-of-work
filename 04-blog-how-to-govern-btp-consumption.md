# How to Govern SAP BTP Consumption Before It Governs You

*By Dhileep Reddy Rupireddy, SAP Architect: BASIS, HANA and BTP*

Most BTP cost surprises are not pricing problems. They are ownership problems. A subaccount created for a proof of concept quietly becomes production. Entitlements are assigned "just in case" and never returned. HANA Cloud is sized for go live peak and never revisited. Then the quarterly bill arrives and everyone acts surprised.

Here is the governance model I put in place on BTP landscapes, in the order that produces savings fastest.

## 1. Give every subaccount an owner and a purpose

List every global account, directory and subaccount. For each one record: business purpose, owner team, environment type, cost centre. Anything with no owner is either adopted within 30 days or deleted. This single exercise usually finds the forgotten PoC landscapes still consuming entitlements.

## 2. Rationalise entitlements against actual consumption

Compare assigned entitlements with consumed metrics per service. The usual findings: Integration Suite capacity tiers above message volume, unused application runtime instances, HANA Cloud capacity units held for a migration that finished months ago. Return what is not consumed. Entitlement sitting in a subaccount is spend waiting for a reason.

## 3. Right size the always on services

HANA Cloud, Integration Suite and application runtimes run whether anyone logs in or not. Check memory and compute utilisation over a full business cycle, including month end, then size to evidence rather than fear. For non production, evaluate scheduled stop/start or smaller tiers where the service model allows it.

## 4. Consolidate subaccounts with intent

Subaccount sprawl multiplies minimum footprints and hides consumption. Consolidate by environment and domain with a clear isolation rationale: production isolation is architecture, five identical dev subaccounts is archaeology.

## 5. Run a monthly consumption review, 45 minutes, same agenda

- Consumption vs forecast by subaccount and service, top 5 movers explained
- Entitlements assigned vs consumed, returns agreed with owners
- Idle and orphaned resources list, deletion dates committed
- Upcoming demand: projects, migrations, seasonal peaks, reserved capacity decisions
- Savings log: action, baseline, measured effect, owner

The meeting is short because the data pack is prepared before it. No data pack, no meeting, and that itself becomes the escalation.

## 6. Measure savings honestly

Freeze a baseline month. Record each action and its expected effect. Measure actual consumption after the change over a comparable period. Report gross saving, and separately report growth from new demand, so a growing business does not hide good governance and good governance does not claim credit for a quiet month.

## 7. Put guardrails in the platform, not in a slide

- Budget alerts per subaccount with owner notification before the limit, not after
- Naming and tagging standard so consumption can be attributed without detective work
- Provisioning checklist: purpose, owner, entitlement estimate, review date
- Decommissioning checklist as part of every project closure

## The result

Governance does not slow innovation down. It removes the tax that idle resources place on the budget that innovation needs. The landscapes I run this way spend their BTP budget on interfaces, extensions and analytics that the business can name, and that is the only consumption worth defending.

*I write about SAP BTP architecture, hybrid connectivity, RISE conversions and platform operations. Connect with me on LinkedIn: https://www.linkedin.com/in/dhileepreddy-rupireddy-153aa260*
