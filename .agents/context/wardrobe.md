# Wardrobe Project Context

This document defines project-specific goals, constraints, and design priorities for Wardrobe. It supplements the general Engineering Standards and Testing Standards.

Use the Rust skill for language-specific guidance and the Wardrobe skill for public API usage and integration guidance.

## Project Goals

- Provide a high-performance hierarchical document database.
- Support embedded and remote database execution with consistent operation semantics.
- Support structured and nested documents without requiring consumers to manually manage relational mappings.
- Provide a lightweight embedded database suitable for incorporation into other applications.
- Support progression toward enterprise-scale deployments without compromising embedded usage.
- Maintain a small, consistent, and predictable public API.

## Architectural Boundaries

- Preserve the separation between the database engine, server, client, administrative tools, and language bindings.
- The engine owns database execution, storage, indexing, validation, and consistency.
- The client provides access to the database without assuming ownership of storage initialization.
- Administrative tools and language bindings must not independently implement database behavior.
- Embedded execution must not require a running database server or network transport.
- Preserve consistent behavior across embedded, TCP, and Unix socket execution.
- Keep libwardrobe suitable for direct integration into external applications.

## Document and Drawer Model

- Use singular drawer and resource names.
- Preserve the hierarchical document model and parent-child relationships.
- Nested document storage must remain transparent to consumers.
- Maintain consistency between parent and child records.
- Do not require consumers to manually reconstruct hierarchical documents.
- Do not introduce relational database concepts that undermine the document model.

## Storage and Durability

- Preserve data integrity, durability, and recoverability.
- Maintain established write-ahead logging and checkpoint guarantees.
- Preserve consistency between stored records, indexes, and catalog metadata.
- Avoid unnecessary metadata persistence and storage synchronization.
- Prefer set-based operations over repeated individual record operations.
- Preserve compatibility with established storage formats unless a format change is explicitly authorized.
- Do not trade durability or consistency for performance without explicit authorization.

## Performance

- Prioritize read, write, query, and deletion performance.
- Avoid unnecessary disk access, serialization, deserialization, copying, and memory allocation.
- Use applicable indexes rather than scanning records unnecessarily.
- Avoid repeatedly persisting metadata that can safely be deferred to established checkpoint operations.
- Ensure bulk operations benefit from shared execution and synchronization.
- Consider performance across embedded and remote execution.
- Preserve meaningful benchmark comparisons when modifying performance-sensitive functionality.

## Public Interface Consistency

- Preserve the canonical RUDIC operation model.
- Maintain consistent operation names and semantics across the engine, client, CLI, graphical administration tools, and language bindings.
- Do not introduce alternative operation vocabularies for individual interfaces.
- Maintain consistent filtering, options, results, and error behavior across supported execution mechanisms.

## Security

- Preserve certificate-based remote connection requirements.
- Enforce authorization consistently across applicable execution boundaries.
- Do not introduce alternative authentication mechanisms that bypass established security requirements.
- Keep transport security separate from database execution and storage responsibilities.

## Enterprise Readiness

- Preserve architectural boundaries that allow future replication, clustering, high availability, and horizontal scaling.
- Do not prematurely implement distributed infrastructure without explicit requirements.
- Do not impose distributed execution overhead on embedded deployments.
- Preserve the ability to administer, monitor, back up, restore, and maintain databases independently of consuming applications.

## Consumer Integration

- Maintain the Wardrobe skill as the consumer-facing integration reference.
- Ensure authorized public API changes are reflected in the Wardrobe skill and applicable public documentation.
- Consumers should not need to inspect Wardrobe's internal implementation to integrate with it.
