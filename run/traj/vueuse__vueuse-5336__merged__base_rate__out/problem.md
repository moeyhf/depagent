BUG | `onClickOutside` | Detecting iFrame clicks fails if the iFrame is within a custom element Shadow DOM, even when enabling `detectIframe` option
### Describe the bug

`onClickOutside` doesn't trigger when clicking an iframe which is wrapped in a custom element within a Shadow DOM, even if `detectIframe` is enabled.
This is because `detectIframe` actually verifies that the activeElement is an iFrame so it won't detect clicks in custom elements. I confirmed that the window `blur` event is indeed firing when clicking the iframe, but onClickOutside is not triggering.

Could the check be made broader, to trigger any time the window loses focus?

### Reproduction

https://stackblitz.com/edit/vitejs-vite-jcsqmkbs?file=src%2FApp.vue

### System Info

```Shell
  System:
    OS: Linux 5.0 undefined
    CPU: (8) x64 Intel(R) Core(TM) i9-9880H CPU @ 2.30GHz
    Memory: 0 Bytes / 0 Bytes
    Shell: 1.0 - /bin/jsh
  Binaries:
    Node: 22.22.0 - /usr/local/bin/node
    Yarn: 1.22.19 - /usr/local/bin/yarn
    npm: 10.8.2 - /usr/local/bin/npm
    pnpm: 8.15.6 - /usr/local/bin/pnpm
  npmPackages:
    @vueuse/core: ^14.2.1 => 14.2.1 
    vue: ^3.2.25 => 3.5.30
```

### Used Package Manager

npm

### Validations

- [x] Follow our [Code of Conduct](https://github.com/vueuse/vueuse/blob/main/CODE_OF_CONDUCT.md)
- [x] Read the [Contributing Guidelines](https://github.com/vueuse/vueuse/blob/main/CONTRIBUTING.md).
- [x] Read the [docs](https://vueuse.org/guide).
- [x] Check that there isn't [already an issue](https://github.com/vueuse/vueuse/issues) that reports the same bug to avoid creating a duplicate.
- [x] Make sure this is a VueUse issue and not a framework-specific issue. For example, if it's a Vue SFC related bug, it should likely be reported to https://github.com/vuejs/core instead.
- [x] Check that this is a concrete bug. For Q&A open a [GitHub Discussion](https://github.com/vueuse/vueuse/discussions).
- [x] The provided reproduction is a [minimal reproducible example](https://stackoverflow.com/help/minimal-reproducible-example) of the bug.
