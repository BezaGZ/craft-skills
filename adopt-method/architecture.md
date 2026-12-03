# Structure, architecture and patterns: options with sources

Only if the owner decides to evolve the structure. Options are presented, not a single
answer, and applied gradually. A pattern is used only if it solves a present problem; no
"just in case" patterns. The planner reads this file when a plan proposes a pattern.

## Folder organization
| Option | Idea | Source |
|---|---|---|
| Screaming architecture | Folders state the domain (sales, inventory), not the framework | Martin, "Screaming Architecture" (blog, 2011); *Clean Architecture* (2017) |
| By feature | Each feature groups its pieces | Official style guides of each framework (verify in `stack.md`) |
| By layer | Presentation, domain, data | Fowler, *Patterns of Enterprise Application Architecture* (2002), ch. 1 |

## Architecture
| Pattern | When | Source |
|---|---|---|
| Modular monolith | A single deployment with clearly bounded modules | No single verified source; verify boundaries with a stack tool (`stack.md`) |
| Ports and adapters | Isolate the domain from the database and external services | Cockburn, "Hexagonal Architecture" (2005) |
| Anticorruption layer | Integrate with an old or external system without polluting the new model | Evans, *Domain-Driven Design* (2003) |
| Tactical DDD | Rich business rules (aggregates, value objects) | Evans (2003); Vernon (2013) |

## Design patterns
| Pattern | Problem it solves | Source |
|---|---|---|
| Service Layer | Business rules scattered across controllers | Fowler, PoEAA (2002) |
| Repository | Data access mixed with logic | Fowler, PoEAA (2002) |
| Unit of Work | Changes of one operation that must be saved together | Fowler, PoEAA (2002) |
| Active Record / Data Mapper | Choose by domain complexity and the stack's ORM | Fowler, PoEAA (2002) |
| Strategy | Interchangeable variants (taxes, discounts, payment methods) | Gamma et al. (1994) |
| Adapter | Integrate an external service with a different interface | Gamma et al. (1994) |
| Factory | Object creation with rules | Gamma et al. (1994) |

Other options, only when the problem appears: transactional outbox for events that must
not be lost (Richardson, microservices.io).

## Changing without stopping the system
| Technique | Use | Source |
|---|---|---|
| Seams | Places to change behavior without editing the code, so it can be tested | Feathers (2004), ch. 4 |
| Characterization tests | Pin down behavior before moving code | Feathers (2004), ch. 13 |
| Strangler Fig | Replace piece by piece around the old system | Fowler (rev. 2024) |
| Branch by Abstraction | Swap an implementation behind an interface | Fowler, martinfowler.com (2014) |
| Parallel Change | Incompatible changes in three phases | Sato, martinfowler.com (2014) |
| Small-step refactoring | Change structure without changing behavior | Fowler, *Refactoring*, 2nd ed. (2018) |

## Automated verification
Ford, Parsons and Kua, *Building Evolutionary Architectures* (2017): every adopted
architecture rule is verified with a stack tool (fitness function), in CI if there is
one. If it cannot be verified, it is documented in an ADR.
