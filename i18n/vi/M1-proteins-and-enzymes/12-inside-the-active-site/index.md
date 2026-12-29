---
title: Bên trong trung tâm hoạt động
source: content/M1-proteins-and-enzymes/12-inside-the-active-site/index.md
source_hash: "8af97db2"
translator: agent:m1-ch12
reviewed_by: ""
---

::: figure fig:m1-12-opening-plate {fig=m1-12-opening-plate width=1 alt="Ba protein vẽ bằng dải ruy băng ở cùng một tỉ lệ, mỗi protein có vài mạch bên được vẽ nổi lên thành que. Phần a, chymotrypsin: hai cái thùng ghép từ các sợi duỗi, với một serine, một histidine và một aspartate ở giữa. Phần b, lysozyme: một nếp gấp tròn có một chuỗi ba đơn vị đường nằm trong khe ở phía trên, và một glutamate cùng một aspartate ở xa hơn trong khe. Phần c, carbonic anhydrase: một phiến rộng gồm các sợi duỗi, ở giữa có một ion zinc do ba histidine giữ. Một thanh tỉ lệ đánh dấu hai nanômét."}
Ba enzyme ở cùng một tỉ lệ, vẽ từ toạ độ của chúng trong Protein Data Bank. (a) Chymotrypsin của bò, mục 4CHA [@tsukada1985]. (b) Lysozyme của lòng trắng trứng gà với ba đơn vị đường trong khe, mục 1HEW [@cheetham1992]. (c) Carbonic anhydrase II của người với ion zinc, mục 2CBA [@hakansson1992]. Dải ruy băng là đường đi của chuỗi. Các que là vài mạch bên mà chương này nói tới.
:::

Hãy ăn một quả trứng luộc. Trong ruột non của bạn, các chuỗi protein dài của lòng trắng gặp nước, và nước có thể cắt một [[peptide-bond|liên kết peptide]]. Nhưng tự nó thì nước không hề vội. Với một liên kết nằm bên trong một peptide nhỏ ở 25 °C và pH trung tính, sau khoảng 600 năm vẫn còn một nửa số liên kết [@radzicka1996]. Không ai ngồi đợi để có con số ấy: người ta cắt các liên kết ở nhiệt độ cao, rồi kéo dài các tốc độ xuống tới 25 °C.

Bữa trưa của bạn không mất hàng thế kỉ. Tuyến tuỵ đổ chymotrypsin vào ruột. Chymotrypsin là một [[enzyme|enzyme]], tức là một protein làm phản ứng nhanh lên và đi ra khỏi phản ứng mà không đổi. Với một enzyme của vi khuẩn làm việc theo cùng một cách, phản ứng nhanh lên ít nhất một nghìn triệu lần [@carter1988]. Chymotrypsin có 241 amino acid trong ba chuỗi nối với nhau, và phần lớn chúng không bao giờ chạm vào liên kết bị cắt. Công việc được làm trong một chỗ lõm nhỏ trên bề mặt, gọi là trung tâm hoạt động, bởi một nhúm [[side-chain|mạch bên]].

Quả trứng sống cũng có một enzyme của riêng nó: lysozyme, kẻ cắt các chuỗi đường trong thành của vi khuẩn. Và trong lúc bạn tiêu hoá, hồng cầu trong máu bạn chở carbon dioxide đi nhờ một enzyme thứ ba, carbonic anhydrase. Một phân tử của nó có thể xử lí khoảng hai triệu phân tử khác trong một giây [@wistrand1981]. Ba enzyme này có ba hình dạng và làm việc trên ba loại liên kết khác nhau. Vậy mà hãy nhìn các que trong @fig:m1-12-opening-plate: enzyme nào cũng dựa vào vài mạch bên, được tất cả các mạch bên khác giữ đúng chỗ.

**Ba mạch bên đặt đúng chỗ làm được điều gì mà nước không làm nổi trong 600 năm?**

## Mục tiêu

Sau chương này bạn có thể:

- kể tên bốn việc mà một mạch bên làm trong trung tâm hoạt động, và những mạch bên làm được từng việc;
- đọc một đợt vọt trên đồ thị sản phẩm theo thời gian, và nói nó cho biết gì về các bước của một enzyme;
- vẽ sáu bước mà chymotrypsin dùng để cắt một liên kết peptide, với mỗi cặp electron và mỗi proton ở đúng chỗ;
- nói một tinh thể, một chất trung gian bị bắt giữ và một mạch bên bị thay cho thấy điều gì, và mỗi thứ còn bỏ ngỏ điều gì;
- giải thích lysozyme mở một chuỗi đường ra sao, và carbonic anhydrase biến carbon dioxide thành bicarbonate như thế nào.

## Bạn đã sẵn sàng chưa?

Hãy trả lời bốn câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi.

::: check chk:m1-12-ready
1. Trong một [[acyl-transfer|sự chuyển nhóm acyl]], một nucleophile cộng vào carbon của nhóm carbonyl, rồi một nhóm rời đi. [[tetrahedral-intermediate|Chất trung gian tứ diện]] là gì, và điện tích âm của nó nằm ở đâu? (F3, Chương 11.)
2. Vì sao một [[amide|amide]] khó cắt hơn một [[ester|ester]]? (F3, Chương 11.)
3. Một acid có [[pka|pKa]] bằng 6,6. Ở pH 7,4 dạng nào nhiều hơn, dạng có proton hay dạng không có? (F2, Chương 14.)
4. Một [[catalyst|chất xúc tác]] thay đổi điều gì trong một phản ứng, và để nguyên điều gì? (F2, Chương 12.)
:::

## Bản đồ của chương

@fig:m1-12-chapter-map cho thấy lối đi. Bạn bắt đầu với những việc mà một mạch bên có thể làm. Sau đó bạn đi theo chymotrypsin, từ một màu vàng trong ống nghiệm năm 1954 đến một cơ chế sáu bước, rồi tháo cỗ máy ra để xem mỗi bộ phận đáng giá bao nhiêu. Lysozyme và carbonic anhydrase dùng cùng những công cụ ấy trên các liên kết khác.

::: figure fig:m1-12-chapter-map {fig=m1-12-chapter-map width=1 alt="Một hàng sáu hình tròn nối nhau bằng mũi tên. Các công cụ: một mạch bên có một proton. Đợt vọt: một đường cong nhảy lên rồi đi lên chậm. Bộ ba: ba hình nhỏ xếp thành hàng. Tháo một bộ phận: ba cột thấp dần. Hai enzyme nữa: một chuỗi vòng đường và một ion zinc. Một hơi thở: một hồng cầu trong một mạch hẹp."}
Lối đi qua chương: bốn chặng với chymotrypsin và họ hàng của nó, một chặng với lysozyme và carbonic anhydrase, và một chặng trong một cơ thể sống.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho ba câu hỏi này, và giữ tờ giấy lại. Một phỏng đoán sai cũng đáng có: bạn sẽ nhận ra đúng lúc mình đổi ý.

1. Chymotrypsin cắt một cơ chất và một sản phẩm màu vàng hiện ra. Bạn trộn một lượng enzyme với rất nhiều cơ chất và đo màu vàng ngay từ một phần mười giây đầu tiên. Hãy vẽ đường cong.
2. Ba mạch bên làm việc cắt. Bạn thay một trong ba bằng một mạch bên nhỏ và trơ, và enzyme chậm đi 10 000 lần. Bây giờ bạn thay cả ba. Bạn nghĩ nó chậm đi bao nhiêu lần?
3. Carbonic anhydrase cần phân tử nước của nó mất một proton. Proton ấy có thể đi đâu, khoảng một triệu lần trong một giây?

Câu trả lời nằm ở @sec:the-burst-of-chymotrypsin, @sec:take-a-part-out-of-an-enzyme và @sec:carbonic-anhydrase-and-its-zinc.
