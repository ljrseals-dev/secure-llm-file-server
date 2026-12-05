# Client-Style vs Prompt-Level vs Architectural Integration

## Three Approaches Compared

| Approach | Where security lives | Can protect weights? | Can protect runtime state? | Resistant to prompt injection? | Coverage of 7 use cases |
|----------|----------------------|----------------------|----------------------------|--------------------------------|-------------------------|
| **Client-style** | Gateway / browser extension / thin proxy | No | No | Partially (input filtering) | Partial (mainly 4) |
| **Prompt-level completeness** | System prompt + instruction hierarchy | No | No | No (injection can override) | Almost none |
| **Five-Plane architectural** | Independent planes outside the model | Yes | Yes | Yes (model is untrusted) | All 7 |

## Why Prompt-Level Completeness Fails

Security properties that depend on the model “obeying” a system prompt are not enforceable. The model is an untrusted intermediary. Any instruction can be overridden by a successful injection or by model misbehavior. Therefore:

- Access control must be enforced *before* the model sees the request or *after* it produces output, never solely inside the prompt.  
- Weight protection and runtime integrity cannot be expressed in natural language instructions.

## Recommended Hybrid

- Keep a **thin client-side or gateway filter** for PII redaction and obvious injection patterns (cheap outer layer).  
- Put all hard guarantees (weights, runtime integrity, confidentiality, containment) into the **Five-Plane architecture**.  
- Never claim that a clever system prompt constitutes “complete” security.

This hybrid is the practical recommendation of the present package.
