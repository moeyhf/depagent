$each  fails on partial data
  In v2.1.1 If I fed
```
{
    "input": {},
    "output": {}
 }
```
into
```
(
    $output := $each(input.data, function ($v,$k) {
        $v
    })
)
```
it would just silently ignore that $input.data was undefined,  but in v2.2.1 t throws an exception for Cannot convert undefined or null to object"

My understanding is that JSONata is designed to treat undefined values as noop, and I can;t see anything in the v2.2.1 release notes that calls this out as a change so this seems more of a bug that a v2.2.1 feature.

 
