---
title: Không bao giờ hai chiều cùng lúc
source: content/M2-metabolism/12-building-fats-and-cholesterol/03-never-both-ways-at-once.md
source_hash: "aa8f32cb"
translator: agent:m2-ch12
reviewed_by: ""
---

Sau một bữa cơm, gan của bạn có nhiều đường hơn mức nó dùng được, và một phần được làm thành chất béo. Khuya hôm ấy cũng lá gan đó đốt chất béo, và gửi một phần đi dưới dạng [[ketone-body|thể ketone]] cho não. Nếu cả hai việc chạy cùng lúc, hai nguyên tử carbon sẽ cứ đi vòng tròn, và sản phẩm duy nhất là nhiệt.

Điều gì ngăn chuyện đó? Trước hết hãy xem hai con đường cách nhau bao xa. @cmp:m2-12-making-and-breaking đặt chúng cạnh nhau.

::: compare cmp:m2-12-making-and-breaking (Làm ra palmitate và phá nó)
| | Làm ra | Phá đi |
| --- | --- | --- |
| Phòng của tế bào | bào tương | chất nền của ti thể |
| Cái gì giữ mạch | cánh tay của enzyme tổng hợp | coenzyme A |
| Mảnh hai carbon | đi vào từ malonyl-CoA, và carbon dioxide rời đi | rời ra dưới dạng acetyl-CoA |
| Electron | lấy từ 14 NADPH | trao cho 7 NAD và 7 FAD |
| ATP | tiêu 7 cho carbon dioxide | tiêu bằng giá của 2 để bắt đầu |
| Dụng cụ | một enzyme lớn (ở động vật) | nhiều enzyme riêng lẻ |
| Dạng của nhóm OH trên đường | bàn tay phải (D) | bàn tay trái (L) |
| Khi nào | sau một bữa nhiều đường | giữa các bữa ăn và khi làm việc lâu |
:::

Về hoá học, hai bên gần như là ảnh trong gương của nhau: nối và cắt, lấy electron và cho electron. Nhưng không có dụng cụ nào dùng chung. Ngay cả nhóm OH ở giữa vòng cũng là bàn tay trái trên đường này và bàn tay phải trên đường kia [@nelson2021] (Tập F3, Trái và phải). Một enzyme của [[beta-oxidation|beta oxi hoá]] không dùng được thứ đang treo trên enzyme tổng hợp.

Chương 1 đã hứa điều này: con đường xây không phải là con đường phá chạy ngược. Lý do nằm ở hai hàng về electron và ATP. Phá thì xuống dốc. Làm cũng phải xuống dốc, theo chiều kia, và muốn thế nó dùng những electron mạnh hơn và nhiều ATP hơn.

::: check chk:m2-12-which-road
Trong một dịch chiết trong suốt của gan, NADPH mất dần, và dịch chiết ngừng làm việc khi bạn lấy bicarbonate đi. Con đường nào trong hai con đường đang chạy? Hãy nêu thêm hai thứ bạn có thể đo để chắc chắn.
:::

## Một chuyến khứ hồi tốn bao nhiêu

::: example ex:m2-12-round-trip (Làm ra một palmitate rồi lại phá nó)
Ta tính bằng ATP, như Chương 11: một NADH trong chất nền đáng giá 2,5 và một FADH₂ đáng giá 1,5. Ta tính một NADPH như một NADH, vì electron của nó lẽ ra có thể đem đốt.

*Làm ra.* 7 ATP và 14 NADPH: $7 + 14 \times 2.5 = 42$. Con đường của citrate tốn một ATP cho mỗi nhóm trong 8 nhóm acetyl: $42 + 8 = 50$.

*Phá đi, tới acetyl-CoA.* 7 FADH₂ và 7 NADH, trừ 2 để bắt đầu: $7 \times 1.5 + 7 \times 2.5 - 2 = 26$.

*Phần mất.* $50 - 26 = 24$. Một tế bào chạy cả hai con đường sẽ mất 24 ATP cho mỗi mạch mà không được gì.

*Đặt cạnh toàn bộ.* Palmitate bị đốt tới cùng cho 106 ATP (Chương 11). Trong đó 8 acetyl-CoA mang lại $8 \times 10 = 80$ ở chu trình Krebs, và $80 + 26 = 106$.
:::

## Một phân tử đứng ở cửa

Hai phòng vẫn chưa đủ. Một mạch mới có thể đi qua cửa vào chất nền và bị đốt ngay khi vừa làm xong. Cửa cho các mạch dài là [[carnitine-shuttle|con thoi carnitine]] của Chương 11. Chính malonyl-CoA của Mục 1 đóng cửa ấy lại. @fig:m2-12-door cho thấy cả hai trạng thái.

::: figure fig:m2-12-door {fig=m2-12-door width=1 alt="Hai nửa có cùng các phần. Trái, sau bữa ăn: các mũi tên đậm dẫn từ đường qua malonyl-CoA tới một mạch, và một đường có đầu bẹt đóng cửa carnitine. Phải, sau một đêm không ăn: malonyl-CoA nhỏ và xám, cửa mở, và mạch đi qua cửa."}
Malonyl-CoA vừa là mảnh xây vừa là tín hiệu. Trong lúc các mạch được làm ra, nó đóng cửa dẫn tới nơi các mạch bị đốt.
:::

Vì sao đây là một tín hiệu tốt? Acetyl-CoA nằm trên cả hai con đường, nên lượng của nó không nói được nhiều. Malonyl-CoA chỉ nằm trên một con đường: nó đi tới chất béo và hầu như không đi đâu khác. Có nhiều malonyl-CoA nghĩa là chất béo đang được làm ra. Cũng phân tử ấy gắn vào enzyme đầu tiên của cửa carnitine và làm nó ngừng.

::: evidence ev:m2-12-malonyl-coa-shuts-the-door (Có phải malonyl-CoA đóng cửa không?)
*Câu hỏi.* Trong một lá gan đang làm chất béo, có thứ gì đó ghìm việc đốt acid béo lại. Đó có phải là malonyl-CoA không, và nó tác động ở bước nào?

*Phương pháp.* Denis McGarry, Guy Mannaerts và Daniel Foster làm việc với gan chuột cống. Họ cho gan oleate, một acid béo dài thường gặp, và đo các thể ketone đi ra. Rồi họ thêm malonyl-CoA [@mcgarry1977].

*Đối chứng.* Cũng phép thử ấy với octanoate. Mạch này có tám nguyên tử carbon, và nó vào chất nền không cần carnitine. Mọi bước sau cánh cửa đều giống nhau cho cả hai.

*Kết quả.* Malonyl-CoA ghìm việc dùng oleate và để nguyên việc dùng octanoate. Tác dụng ấy mất đi khi malonyl-CoA được lấy ra. Nó có hiệu lực ở những nồng độ giống như người khác đã tìm thấy trong gan chuột được ăn no [@mcgarry1977].

*Loại trừ.* Một cái phanh đặt lên chính beta oxi hoá, hay lên việc làm ra thể ketone. Cái nào trong hai cái ấy cũng sẽ chặn luôn octanoate. Cái phanh nằm ở bước đầu của cửa carnitine.

*Còn bỏ ngỏ.* Các mô khác nhau. Để có cùng tác dụng, gan cần nhiều malonyl-CoA hơn cơ khoảng mười lần [@foster2012].
:::

Cơ hầu như không làm chất béo để dự trữ, vậy mà nó vẫn làm malonyl-CoA. Có hai loại carboxylase. Một loại trôi trong bào tương và nuôi enzyme tổng hợp. Loại kia nằm ở mặt ngoài của ti thể, sát cánh cửa, và thứ nó làm ra được dùng làm phanh [@wakil2009].

::: check chk:m2-12-short-chain
Vì sao McGarry và các đồng nghiệp chọn octanoate làm đối chứng, mà không chọn nước?
:::

## Ai vặn vòi?

Vậy là lượng malonyl-CoA quyết định, và carboxylase làm ra nó. Enzyme này nghe nhiều tiếng nói cùng lúc [@wakil2009].

- *Citrate bật nó lên.* Nhiều citrate trong bào tương nghĩa là chất nền có nhiều hơn mức nó đốt được. Nguyên liệu tự bật việc dùng chính nó.
- *Những mạch dài trên coenzyme A tắt nó đi.* Chúng là sản phẩm cuối. Đây là [[feedback-inhibition|ức chế ngược]], như ở Tập M1.
- *Một nhóm phosphate tắt nó đi.* Khi tế bào cạn dần ATP, một kinase tên là AMPK gắn phosphate lên cả hai loại carboxylase. Việc làm ngừng lại, cánh cửa mở ra, và việc đốt bắt đầu. Một động tác lo cả hai.

Các hormone cũng lên tiếng qua những nhóm phosphate như thế (Chương 15, Một cơ thể, nhiều cơ quan).

::: check chk:m2-12-low-on-atp
Một tế bào cơ dùng ATP nhanh hơn mức nó làm ra. Hãy đi theo chuỗi sự việc từ AMPK tới chất nền trong bốn bước.
:::

Con người làm bao nhiêu chất béo theo cách này? Ít hơn nhiều người tưởng. Khi tinh bột hay đường thay chỗ chất béo trong thức ăn mà năng lượng vẫn như cũ, gan hầu như không làm thêm chất béo. Cơ thể đốt đường trước và để dành chất béo đã ăn vào. Chỉ khi riêng phần đường ăn vào chứa nhiều năng lượng hơn toàn bộ mức cơ thể dùng thì việc làm chất béo từ đường mới đáng kể [@hellerstein1999]. Đàn ngỗng của Persoz đã bị nhồi vượt xa điểm ấy.

Giờ có một mạch mười sáu nguyên tử carbon nằm trong bào tương. Phần lớn những gì tế bào làm với các mạch mới không liên quan gì tới dự trữ. Nó cần da. Làm sao một mạch nhờn như dầu trở thành một phần của màng?
