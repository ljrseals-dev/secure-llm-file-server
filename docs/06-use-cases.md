# The Seven Use Cases – How the Stack Activates Them

| # | Use Case | Primary Planes | Key Recipes |
|---|----------|----------------|-------------|
| 1 | Self-hosted / on-prem LLM with strong confidentiality | 1, 2, 3, 5 | 07, 08, 10, 11 |
| 2 | Protection of proprietary model weights | 1, 2 | 03, 07, 08 |
| 3 | Research & hardening of linear / fast-weight models | 3, 1 | 01, 10, 12 |
| 4 | Observable, diagnosable, hardened inference stacks | 4, 5 | 04, 05, 06, 09 |
| 5 | Confidential Computing (TDX + NVIDIA CC) deployments | 2 | 08, 11 |
| 6 | Supply-chain & artifact security | 1 | 03, 07 |
| 7 | Academic / first-principles study | all (docs) | theorems + all recipes |

## Recommended Activation Order

1. **Plane 1 first** – get artifact hygiene and encryption working (Recipes 03 + 07).  
2. **Plane 4** – stand up basic telemetry so you can see what is happening (Recipes 06 + 09).  
3. **Plane 2** – move inference into a confidential computing environment if hardware is available (Recipe 08).  
4. **Plane 3** – add fast-weight integrity if you use linear / DeltaNet models (Recipes 10 + 12).  
5. **Plane 5** – wire containment and forensic capture (Recipe 11 sidecar).  

At this point all seven use cases are simultaneously active.
