SID L2 POLICY BOUNDARY

This folder is strictly an INTERFACE LAYER.

FORBIDDEN:
- decision making
- reject/allow logic
- routing logic
- verification logic

ALLOWED:
- request forwarding only
- logging only
- parameter mapping only

All decision must be delegated to:
- L1 physics layer
- verification modules (pure functions only)
- protocol core (deterministic only)

This folder must never evolve into a gateway.