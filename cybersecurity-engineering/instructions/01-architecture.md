# Curriculum architecture

1. [Computer science foundations](../packages/01-foundations.md)
2. [Security programming](../packages/02-programming.md)
3. [Network security](../packages/03-network.md)
4. [Linux security](../packages/04-linux.md)
5. [Windows and Active Directory security](../packages/05-windows.md)
6. [macOS security](../packages/06-macos.md)
7. [Web application security](../packages/07-web.md)
8. [API and complex backend security](../packages/08-backend.md)
9. [Reverse engineering](../packages/09-reverse-engineering.md)
10. [Exploit development and vulnerability research](../packages/10-exploit-research.md)
11. [AI LLM and agent security](../packages/11-ai.md)
12. [Cloud and infrastructure security](../packages/12-cloud.md)
13. [Red team and purple team operations](../packages/13-red-team.md)
14. [Bug bounty and disclosure](../packages/14-bug-bounty.md)
15. [Security tools and automation](../packages/15-tooling.md)
16. [Integrated practical assessments](../packages/16-capstones.md)

## Dependency order
Foundations → programming → network/Linux/web → Windows/backend/cloud → reverse engineering → exploit research. AI follows backend and Python foundations; macOS follows systems programming. Bug bounty can begin after web fundamentals. Red team and capstones follow relevant platform tracks. Tooling is cross-cutting.

## Output tree
```text
docs/<package>/<unit>/<lesson>.md
labs/<package>/<unit>/README.md
labs/<package>/<unit>/src/
labs/<package>/<unit>/tests/
validation/<package>/<unit>.md
manifest.yaml
```
Use stable IDs, numbered paths and relative links. Maintain a single glossary and shared reference index.
