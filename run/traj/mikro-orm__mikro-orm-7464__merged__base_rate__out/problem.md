Inline nested embeddable generates wrong column name when parent is null
### Describe the bug

When a parent inline embeddable is set to `null`, nested embeddables fail to generate a correct column name.

We were trying to upgrade from 6.4.15 to 6.6.x and our tests started failing.

### Reproduction

https://github.com/atachh/mikro-nested-embeddable-bug

### What driver are you using?

@mikro-orm/sqlite

### MikroORM version

next

### Node.js version

v24.11.0

### Operating system

MacOS

### Validations

- [x] Read the [Contributing Guidelines](https://github.com/mikro-orm/mikro-orm/blob/master/CONTRIBUTING.md).
- [x] Read the [docs](https://mikro-orm.io/docs).
- [x] Check that there isn't [already an issue](https://github.com/mikro-orm/mikro-orm/issues) that reports the same bug to avoid creating a duplicate.
- [x] Check that this is a concrete bug. For Q&A open a [GitHub Discussion](https://github.com/mikro-orm/mikro-orm/discussions) or join our [Discord](https://discord.gg/w8bjxFHS7X).
- [x] The provided reproduction is a [minimal reproducible example](https://stackoverflow.com/help/minimal-reproducible-example) of the bug.
