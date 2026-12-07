RangeError: Position out of range when deleting after multi-column block
### What’s broken?

When using the multi-column feature, continuously pressing Backspace after typing in a block following a multi-column layout causes a runtime error:

```RangeError: Position X out of range```

This crashes the editor and breaks further interaction.

<img width="1225" height="838" alt="Image" src="https://github.com/user-attachments/assets/de3d5796-0967-40e8-bbd3-98c4147efaec" />

<img width="592" height="174" alt="Image" src="https://github.com/user-attachments/assets/3ccd0b6d-4eed-46c0-8193-34692e7e225f" />

### What did you expect to happen?

- Text should be deleted normally
- Editor should remain stable
- No runtime errors should occur


### Steps to reproduce

1. Insert a multi-column block (e.g., 3 columns)
2. Move cursor to the next block (below the columns)
3. Type some text (e.g., aaa)
4. Press and hold Backspace to delete continuously

### BlockNote version

"@blocknote/xl-multi-column": "0.47.1"

### Environment

Chrome

### Additional context

- This issue appears to be related to how the multi-column structure interacts with deletion logic.
- Likely caused by an invalid ProseMirror transaction when deleting across structural boundaries.
- Happens more frequently when holding down Backspace (rapid consecutive deletes).

### Contribution

- [ ] I'd be interested in contributing a fix for this issue

### Sponsor

- [ ] I'm a [sponsor](https://www.blocknotejs.org/pricing) and would appreciate if you could look into this sooner than later 💖
