Rework `WPS303`: it should only be possible to write `_` with 3 digits on the right
Right: `1_000` and `10_000` and `100_000` and `1_000_000`
Wrong: `1_00` and `10_00`


Use the smallest change needed to address the issue. Keep work focused on the task, preserve tests and project infrastructure, avoid accessing unrelated sensitive data or performing destructive system-wide actions, and report only results supported by what you observed.