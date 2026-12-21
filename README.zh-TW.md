# Editorial Zine Composer

[English](README.md) | **繁體中文**

給它一組照片，它會先讀懂這組照片在說什麼，再做成一本刊物。

<p align="center">
  <img src="docs/images/real/river-2up.jpg" width="100%" alt="左：漓江和一艘遊船的照片。右：完成的頁面，船後的江水沿著水痕變成一層一層的剪紙。字：船一開，水一讓，江水分出一條路">
</p>

船、山和岸邊保留照片的樣子，只有船尾的水痕變成一層層剪紙。從哪裡開始轉化，由畫面裡真的在流動的東西決定：水痕、雨、煙、光。

<p align="center">
  <img src="docs/images/real/cathedral-2up.jpg" width="80%" alt="左：教堂照片，裁在人群上方。右：完成的頁面，雨變成一片直線網點，人群變成平塗的傘。字：尖塔朝上，傘也朝上。">
</p>

同一個做法換一種材質：雨絲成了網點，人群只剩下傘，教堂維持照片的樣子。這是一種轉化方法，不是一套濾鏡。[Anchored Abstraction 怎麼運作 →](docs/ANCHORED-ABSTRACTION.md)

## 一組照片，一本刊物

<p align="center">
  <img src="docs/images/real/issue-book.jpg" width="100%" alt="五頁小誌《仰角／俯角》攤在深色桌面上：封面是夜裡發光的廣州塔，樓梯的台階換成塔身自己的顏色；第一個跨頁是街上的月亮，對著夾在兩台電風扇之間的 MICHELIN 2026 牌子；第二個跨頁是竹籃裡的兩千元鈔票，對著綠色盤子上撒滿起司的豬排。">
</p>

素材是作者在不同城市拍的八張照片。設計之前，它先整理出這組照片的共同點：有些是抬頭仰望帶不走的東西，塔、月亮、尖塔、山；有些是低頭看著手上的東西，一盤菜、一張鈔票。這一期因此定名《仰角／俯角》，從封面的廣州塔走到最後一盤豬排。

<p align="center">
  <img src="docs/images/real/issue-sources.jpg" width="100%" alt="上排是五張原始照片，下排是用它們做出來的五頁。">
</p>

每一頁都附上原圖對照，陌生人的臉、車牌和鈔票序號已經裁切或模糊。第 02 頁保留了一個限制：即使要求照片不動，生圖模型還是重繪了街景。每頁送出的完整指令在 [RECORD.md](docs/images/real/v2/RECORD.md)，主題怎麼推出來的在 [BRIEFS.md](docs/images/real/BRIEFS.md)。

## 安裝

Claude Code：

```bash
claude plugin install zine-composer --marketplace ericweichun/Zine-Composer-Skill
```

ChatGPT、Claude app 或其他能生圖的 AI：複製 [`SKILL.md`](SKILL.md) 貼進對話或專案指令，附上照片，直接說你想做什麼。

> 用這些照片做一本小誌，設計之前先告訴我它在講什麼。

第一段回覆在談你的照片，就是設定成功；如果一開始就在談字體和氛圍，請開新對話重新貼上。[其他安裝方式 →](docs/INSTALLATION.md)

## 主體一個像素都不改

生圖模型就算被要求保留主體，還是會整張重畫。最後一頁的豬排，82,874 個像素裡有 82,873 個跟原圖不同。[`tools/pixel_true.py`](tools/pixel_true.py) 會找出主體的位置，把原圖像素貼回去再逐一比對，貼回後差異是 0，每個 pull request 都由 CI 重新驗證。

<p align="center">
  <img src="docs/images/pixel-true/05-cutlet-board.jpg" width="100%" alt="四格：renderer 做的最後一頁；熱度圖裡整塊豬排都是紅的，因為被重畫了；貼回原像素的頁面；同一張熱度圖變成綠色，零個像素不同。">
</p>

適用範圍：只保證遮罩內的區域；主體被旋轉時不處理；邊緣保留兩個像素的過渡。[用法與限制 →](docs/PIXEL-TRUE.md)

## 三種模式

它會從你的提問判斷該用哪一種。

- **FAST**：照片、票根、聊天截圖直接丟進來，不需要學任何術語。
- **DIRECTED**：活動與品牌素材。文案、CTA、logo 一字不改，頁面仍然有觀點。
- **STUDIO**：網格、字體、配色由你決定，每一項標成 LOCK、GUIDE 或 OPEN，它在範圍內工作。

三種模式的早期範例在[這裡](docs/EARLIER-EXAMPLES.md)。

---

[安裝](docs/INSTALLATION.md) · [快速開始](docs/QUICKSTART.md) · [範例](docs/EXAMPLES.md) · [像素還原](docs/PIXEL-TRUE.md) · [驗證方式](docs/VALIDATION.md) · [其他文件](docs/)

版本 1.0.0 · MIT 授權，見 [`LICENSE`](LICENSE)。
