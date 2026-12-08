# ScrapeBeaver::ValidationError

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **loc** | [**Array&lt;ValidationErrorLocInner&gt;**](ValidationErrorLocInner.md) |  |  |
| **msg** | **String** |  |  |
| **type** | **String** |  |  |
| **input** | **Object** |  | [optional] |
| **ctx** | **Object** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ValidationError.new(
  loc: null,
  msg: null,
  type: null,
  input: null,
  ctx: null
)
```

