[pickers] Time Picker Changes 12 PM to 11:00 PM When Switching PM to AM on March 8 (DST)
### Steps to reproduce

Steps: Live demo: https://stackblitz.com/edit/tjixwd9z?file=src%2FDemo.jsx

1. Open the time picker with the date set to March 8.
2. Set the time to 12:00 PM.
3. Click on the PM field.
4. Type “A” to change PM to AM.
5. Observe the updated time.


### Current behavior

- The time changes to 11:00 PM.
- The hour is unexpectedly decremented.
- This suggests an incorrect hour adjustment during AM/PM toggle, possibly related to DST offset calculations.

### Expected behavior

- The time should change from 12:00 PM to 12:00 AM.
- Only the meridiem should toggle.
- The hour should remain 12.

### Context

- Likely issue with 12-hour to 24-hour conversion logic combined with DST adjustment.
- This has only been observed on March 8.

### Your environment

<details>
  <summary><code>npx @mui/envinfo</code></summary>

```
  Don't forget to mention which browser you used.
  Output from `npx @mui/envinfo` goes here.
```
</details>



**Search keywords**: Time picker, DST, time

**Order ID**: 80452
