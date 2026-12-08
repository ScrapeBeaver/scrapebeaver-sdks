# ScrapeBeaver::VideoItem

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **position** | **Integer** | The video&#39;s place on the page, from 1. |  |
| **title** | **String** |  |  |
| **link** | **String** | Where the video is: its own address on its platform. |  |
| **source** | **String** |  | [optional] |
| **channel** | **String** |  | [optional] |
| **date** | **String** |  | [optional] |
| **duration** | **String** |  | [optional] |
| **snippet** | **String** |  | [optional] |
| **video_id** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::VideoItem.new(
  position: null,
  title: null,
  link: null,
  source: null,
  channel: null,
  date: null,
  duration: null,
  snippet: null,
  video_id: null
)
```

