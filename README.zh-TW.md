# Editorial Zine Composer

[English](README.md) | **繁體中文**

丟一堆照片給它，它先想好這一期要講什麼，再把這一期做出來。

<p align="center">
  <img src="docs/images/real/issue-book.jpg" width="100%" alt="五頁小誌《仰角／俯角》攤在深色桌面上：封面是夜裡發光的廣州塔，樓梯的台階換成塔身自己的顏色；第一個跨頁是街上的月亮，對著夾在兩台電風扇之間的 MICHELIN 2026 牌子；第二個跨頁是竹籃裡的兩千元鈔票，對著綠色盤子上撒滿起司的豬排。">
</p>

放進去的是 Eric 手機裡的八張照片：廣州塔、街上的月亮、割包店、神社竹籃裡的鈔票、一盤豬排、漓江、雨裡的教堂、一條山稜。動手畫之前，skill 先把它看到的寫下來：五張是抬頭拍的，拍的都是帶不走的大東西；剩下的是低頭拍的，拍的是拿在手上的東西。所以這一期叫《仰角／俯角》，從塔一路走到盤子。米其林那頁負責唱反調：從上面評下來的名次，就擺在櫃台的高度，旁邊兩台舊電風扇。

封面寫：廣州塔六百多公尺，從最下面那一階看上去，好像也沒有說很遠。最後一頁回它：抬頭看的那些都還在，這一盤倒是吃完了。

<p align="center">
  <img src="docs/images/real/issue-sources.jpg" width="100%" alt="上排是五張原始照片，下排是用它們做出來的五頁。">
</p>

每一頁都排在它的原始照片下面。陌生人的臉、車牌、鈔票序號，都裁掉或模糊了。第 02 頁看得出限制在哪：明明要求街景照片原樣不動，renderer 還是重畫了一遍，雲和車都跑了位置。每一頁實際送出的指令都記在 [RECORD.md](docs/images/real/v2/RECORD.md)，動手前的閱讀和主題寫在 [BRIEFS.md](docs/images/real/BRIEFS.md)。

## 怎麼用

Claude Code，一行裝好：

```bash
claude plugin install zine-composer --marketplace ericweichun/Zine-Composer-Skill
```

其他地方（ChatGPT、Claude app、任何會生圖的 AI）：複製 [`SKILL.md`](SKILL.md)，貼進對話或專案指令，附上照片，用平常的話講就好。

> 用這些照片幫我做一本小誌。設計之前，先跟我說它在講什麼。

回覆一開頭就在講你照片的想法，就是成功了；一開口就聊字體跟氛圍，開新對話重貼一次。[其他安裝方式 →](docs/INSTALLATION.md)

## 照片還是那張照片

就算叫 renderer 保留主體，它還是會重畫。最後一頁那塊豬排，82,874 個像素裡有 82,873 個跟 Eric 的照片不一樣。[`tools/pixel_true.py`](tools/pixel_true.py) 會找出主體被放到哪裡，把照片本來的像素貼回去，再一個一個比對。

<p align="center">
  <img src="docs/images/pixel-true/05-cutlet-board.jpg" width="100%" alt="四格：renderer 做的最後一頁；熱度圖裡整塊豬排都是紅的，因為被重畫了；貼回原像素的頁面；同一張熱度圖變成綠色，零個像素不同。">
</p>

每次 pull request，CI 都會再驗一次已發布的頁面。它只保證遮罩蓋到的範圍，主體被轉了角度就不處理，邊緣會有兩個像素的過渡。[用法和限制 →](docs/PIXEL-TRUE.md)

## 撕痕跟著真的東西走

兩張單頁。漓江那張，紙只從船尾的水痕開始；教堂那張，雨就是邊界，雨底下的人群變成一把一把傘，看不到任何人的臉。

<p align="center">
  <img src="docs/images/real/river-2up.jpg" width="100%" alt="左：漓江和一艘遊船的照片。右：完成的頁面，船後的江水沿著水痕變成一層一層的剪紙。字：船一開，水一讓，江水分出一條路">
</p>

<p align="center">
  <img src="docs/images/real/cathedral-2up.jpg" width="80%" alt="左：教堂照片，裁在人群上方。右：完成的頁面，雨變成一片直線網點，人群變成平塗的傘。字：尖塔朝上，傘也朝上。">
</p>

這是一種做法，不是一種風格：塔那頁用的是平面色帶，月亮那頁什麼都沒轉化。[Anchored Abstraction 怎麼運作 →](docs/ANCHORED-ABSTRACTION.md)

## 三種用法

它會從你怎麼問，自己判斷是哪一種。

- **FAST**：把口袋倒出來就好，照片、車票、聊天紀錄都行，不用學任何術語。
- **DIRECTED**：做活動素材。文案、CTA、logo 一字不改，頁面照樣有想法。
- **STUDIO**：網格、字體、配色是你的，每一項標成 LOCK、GUIDE 或 OPEN，它在裡面做事。

三種用法的早期範例在[這裡](docs/EARLIER-EXAMPLES.md)，大多用的是 Eric 更早拍的一批照片。

---

[安裝](docs/INSTALLATION.md) · [快速開始](docs/QUICKSTART.md) · [範例](docs/EXAMPLES.md) · [像素還原](docs/PIXEL-TRUE.md) · [怎麼驗證的](docs/VALIDATION.md) · [其他文件](docs/)

版本 1.0.0 · MIT 授權，見 [`LICENSE`](LICENSE)。
