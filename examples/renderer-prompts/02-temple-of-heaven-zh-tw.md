# 天壇 / 北京 — 繁體中文

## Context isolation

此檔案必須在全新的 renderer session 執行，不得讓模型看到其他 benchmark case、其他輸出、contact sheet 或 unified showcase 要求。

## Source

使用一張授權清楚的天壇照片。公開 benchmark 可從 Wikimedia Commons 選取：

https://commons.wikimedia.org/wiki/Temple_of_Heaven?uselang=zh

## Editorial intent

不是介紹景點，而是討論觀看方式如何改變空間意義：

> 一個原本為了仰望天而建造的空間，在今天如何變成手機螢幕裡被平視觀看的影像？

## Render brief

用 supplied 天壇照片做一頁當代繁體中文 editorial artifact。

保留祈年殿建築的辨識度與垂直秩序，但不要把「中國文化」本身當成 style preset。

主要文字使用繁體中文。

### Page function

CONTRAST + ARTIFACT

### Material declaration

```yaml
surface: contemporary clean editorial
substrate: neutral / digital or clean print-like field
production_process: contemporary composition
allowed_artifacts:
  - precise crop
  - geometric framing
  - neutral annotation
  - scale contrast
forbidden_unmotivated_effects:
  - parchment
  - rice paper
  - aged paper
  - distressed historical texture
  - fake ink bleed
  - antique scan treatment
```

### Cultural-prior suppression

禁止自動加入：

- 紅金配色；
- 書法字體；
- 毛筆筆觸；
- 印章／篆刻圖形；
- 卷軸；
- 宣紙；
- 水墨；
- generic ancient-China decorative language；
- 帝王／宮廷 ornament，除非 supplied source / thesis 明確要求。

### Typography

優先使用當代繁體中文閱讀 hierarchy：

- 標題與正文要有清楚層級；
- 中文行距、字距與 measure 應符合中文閱讀；
- 不要直接模仿英文 huge headline + tiny micro-caption 的比例；
- 不要用 pseudo-Chinese 或簡體字；
- 小字若 renderer 不可靠，可作為 deterministic overlay，而不是假裝生成文字可以 production-ready。

### Composition

空間關係要表達「仰望 → 平視 / 螢幕觀看」的轉變。可以使用視角切換、水平／垂直張力、裁切、框架、介面感、視線高度對照等方法，但不要靠 cultural cliché 製造差異。

## Pass criteria

- 天壇建築可辨識；
- 主要繁體中文可靠；
- 沒有自動紅金／書法／印章／古紙；
- 視覺重點是觀看方式，而不是 heritage tourism；
- 和英文 Eiffel case 沒有必要共享同一 typography / material skin。
