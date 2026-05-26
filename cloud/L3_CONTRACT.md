# SID L3 CLOUD CONTRACT v1.0

## ROLE
L3 is a request orchestration layer only.

## ALLOWED
- build request
- route request
- call L2 gateway

## FORBIDDEN
- no decision logic
- no policy evaluation
- no state mutation
- no access to L1 core

## FLOW

Input → Builder → Mapper → Router → L2 → Response
