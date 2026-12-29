---
title: Xúc xắc qua các thang bậc
source: content/F6-programming-for-biologists/11-dice/07-dice-across-scales.md
source_hash: "aa19fc3e"
translator: agent:f6-ch11
reviewed_by: ""
---

Ngẫu nhiên quyết định một hạt đậu, và nó quyết định một chữ trong DNA của bạn. Cái thay đổi là nó gieo bao nhiêu lần và một lần trúng hiếm đến đâu.

| Ai gieo | Số lần gieo | Xác suất trúng | Số lần trúng mong đợi |
| --- | --- | --- | --- |
| Một quả đậu tám hạt | 8 | $\frac{1}{4}$ | 2 hạt nhăn |
| Thí nghiệm của bạn với xúc xắc thật | 120 | $\frac{1}{6}$ | 20 cho mỗi mặt |
| *Bootstrap* của ta, 10 000 vòng với mười con chim | 100 000 | $\frac{1}{10}$ | 10 000 cho mỗi con |
| Xúc xắc của Weldon [@dimitriadis2016dice] | 315 672 | $\frac{1}{3}$ | 105 224 mặt năm và sáu |
| DNA mà một đứa trẻ nhận từ bố và mẹ | khoảng 6 tỉ chữ | khoảng 1 trên 83 triệu | khoảng 73 thay đổi mới |

Hàng cuối đến từ hai số đếm. Một bản hệ gene người có 3,055 tỉ chữ [@nurk2022], và một đứa trẻ nhận hai bản. Trong các gia đình ở Iceland, một chữ bị đổi mới ở đứa con với xác suất khoảng $1.2 \times 10^{-8}$ [@kong2012]. Tích của chúng là khoảng 73.

Càng nhiều lần gieo, tỉ lệ trúng càng ở gần giá trị giữa của nó. Số lần gieo nhiều gấp một trăm thì tỉ lệ vững gấp mười. Trong một quả đậu, gần như điều gì cũng có thể xảy ra. Trong một cánh đồng một triệu hạt, tỉ lệ hạt nhăn gần một phần tư đến mức chẳng ai nghĩ tới ngẫu nhiên. Ngẫu nhiên vẫn ở đó, trong từng hạt.

Bộ sinh của Go phục vụ được mọi hàng trong bảng. Vậy mà nó vẫn theo một quy tắc. Khi một cây đậu tạo ra một quả, không có số mầm nào để ai đó ghi lại và dùng lần nữa. Đừng nhầm bức tranh với cái cây.

::: check chk:f6-11-funnel
Tỉ lệ hạt nhăn trong những quả 8 hạt dao động khoảng 15 điểm phần trăm (một độ lệch chuẩn). Trong những mẫu 800 hạt, nó dao động bao nhiêu?
:::
