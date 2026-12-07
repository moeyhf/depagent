Empty tables with no text content preserved in output
Tables whose cells contain zero text produce empty markdown tables in the output.

## Example

https://en.wikisource.org/wiki/Popular_Science_Monthly/Volume_77/October_1910/The_Moral_Equivalent_of_War

Output starts with:

```
|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
```

This comes from a `<table class="pr_quality">` — a proofreading progress bar rendered as colored cells:

```html
<table class="pr_quality" title="1 validated page, 10 only proofread pages...">
  <tr>
    <td class="quality4" style="width: 8.33%"></td>
    <td class="quality3" style="width: 83.33%"></td>
    <td class="quality2" style="width: 0%"></td>
    <td class="quality1" style="width: 0%"></td>
    <td class="quality0" style="width: 8.33%"></td>
    <td class="qualitye" style="width: 0%"></td>
  </tr>
</table>
```

## Root cause

Defuddle preserves tables as content, but tables with zero text across all cells are visual chrome (progress bars, spacers, layout dividers), never data tables.

## Fix direction

Strip tables where no cell contains text content.
