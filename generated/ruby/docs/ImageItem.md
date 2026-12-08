# ScrapeBeaver::ImageItem

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **position** | **Integer** | The image&#39;s place on the page, from 1. |  |
| **title** | **String** |  |  |
| **link** | **String** | The page the image is on. |  |
| **source** | **String** |  | [optional] |
| **image** | **String** |  | [optional] |
| **image_width** | **Integer** |  | [optional] |
| **image_height** | **Integer** |  | [optional] |
| **thumbnail** | **String** |  | [optional] |
| **thumbnail_width** | **Integer** |  | [optional] |
| **thumbnail_height** | **Integer** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ImageItem.new(
  position: null,
  title: null,
  link: null,
  source: null,
  image: null,
  image_width: null,
  image_height: null,
  thumbnail: null,
  thumbnail_width: null,
  thumbnail_height: null
)
```

