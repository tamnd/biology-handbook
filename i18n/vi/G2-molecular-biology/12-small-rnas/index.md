---
title: Các RNA nhỏ
source: content/G2-molecular-biology/12-small-rnas/index.md
source_hash: "bc07066f"
translator: agent:g2-ch12
reviewed_by: ""
---

::: figure fig:g2-12-opening-plate {fig=g2-12-opening-plate width=1 alt="Ba cây dã yên thảo đứng cạnh nhau, mỗi cây có một bông hoa lớn năm thuỳ nhìn từ phía trước. Hoa bên trái màu tím, hoa ở giữa màu trắng, hoa bên phải màu trắng với năm dải tím, mỗi thuỳ một dải. Các chữ bên dưới ghi: không thêm gene, thêm một gene, thêm một gene."}
Những cây dã yên thảo năm 1990, vẽ lại theo bài báo. Cả ba cây đều có gene cho màu tím của riêng mình. Cây ở giữa và cây bên phải nhận thêm một bản sao của gene ấy.
:::

Đáng lẽ sẽ có một cây dã yên thảo tím hơn mọi cây trước nó. Carolyn Napoli, Christine Lemieux và Richard Jorgensen làm việc ở một công ty cây trồng tại California. Họ lấy gene của một enzyme mà sắc tố tím cần đến, rồi đưa thêm một bản sao của nó vào cây. Thêm gene thì thêm enzyme, thêm enzyme thì thêm màu: họ hi vọng như vậy.

Rồi cây nở hoa. Nhiều bông vẫn tím như trước. Nhưng ở 42 phần trăm số cây có gene thêm vào, hoa lại trắng, hoặc trắng có hoạ tiết tím (@fig:g2-12-opening-plate). Gene thêm vào không chỉ thất bại. Nó kéo cả gene sẵn có của cây cùng im theo [@napoli1990].

Trong những năm sau, chuyện lạ ấy hiện ra ở nấm và ở giun, dưới những tên khác. Không ai nói được làm sao một gene có thể bắt bản sinh đôi của nó im lặng. **Làm sao một tế bào dùng được một mẩu RNA dài 22 chữ để tìm ra một bản tin giữa hàng nghìn bản tin, và bắt nó im?**

Bạn sẽ thấy một thí nghiệm mà phát hiện nằm ở chính phần đối chứng. Bạn sẽ tháo bộ máy ra và xem nó cắt ở đâu. Và bạn sẽ cầm bút chì dò một bản tin thật, để tìm những chỗ mà một RNA nhỏ đậu xuống.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích vì sao những cây dã yên thảo trắng chống lại ý "thêm gene thì thêm sản phẩm";
- đọc một bảng có RNA có nghĩa, RNA đối nghĩa và RNA mạch kép, và nói mỗi đối chứng loại trừ điều gì;
- kể trong bốn bước làm sao một RNA mạch kép dẫn tới vết cắt trên một bản tin, và đánh dấu vết cắt ấy;
- kể một con giun đã cho thấy thế nào rằng một gene có thể hoạt động mà không làm ra protein;
- tìm những chỗ mà một microRNA có thể đậu trên một bản tin thật, và đếm xem ngẫu nhiên cho bao nhiêu chỗ;
- nói các RNA nhỏ làm gì ở một cây, một con giun và một con thú.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:g2-12-ready
1. Hãy viết RNA bắt cặp với 5'-UCAGGG-3', từ đầu 5' đến đầu 3' của chính nó. (Chương 2, Chuỗi xoắn kép.)
2. Một ribosome đọc bản tin từ codon mở đầu đến codon dừng. Phần của bản tin nằm sau codon dừng gọi là gì, và nó có được dịch mã không? (Chương 8, Dịch mã.)
3. Một bản tin được làm ra với tốc độ $s$ và mất đi với hằng số $k$. Mức ổn định của nó là bao nhiêu, và mức ấy ra sao khi $k$ tăng gấp đôi? (Chương 10, Điều hoà gene ở vi khuẩn.)
4. Một thể đột biến thiếu gene *a* có quá nhiều một protein, còn một thể đột biến thiếu gene *b* không có protein ấy. Thể đột biến kép cũng không có. Nhiều khả năng *a* tác động qua *b*, hay *b* qua *a*? (Tập G1, Các gene cùng hoạt động.)
5. Đối chứng trong một thí nghiệm dùng để làm gì? (Tập F1.)
:::

## Bản đồ của chương

@fig:g2-12-chapter-map cho thấy lối đi. Mục 1 và 2 là *câu đố* cùng phép thử đã giải được một nửa của nó. Mục 3 và 4 cho thấy *cách hoạt động*, trước hết với RNA từ bên ngoài, rồi với một gene của chính tế bào. Mục 5 và 6 nhìn các RNA nhỏ *khi làm việc*, trên một bản tin và trong cả một cây hay một con vật.

::: figure fig:g2-12-chapter-map {fig=g2-12-chapter-map width=1 alt="Một bản đồ có sáu ô đánh số xếp thành ba hàng, nối nhau bằng mũi tên. Câu đố: 1 dã yên thảo trắng và 2 hai mạch. Cách hoạt động: 3 những mảnh ngắn và 4 gene của một con giun. Khi làm việc: 5 tìm một bản tin và 6 trong tự nhiên. Mỗi ô có một hình vẽ nhỏ về chủ đề của nó."}
Lối đi qua chương. Các số là các mục, và các mũi tên cho biết thứ tự.
:::

## Tiên đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Một RNA bắt cặp với bản tin thì sẽ chặn bản tin. Một RNA có *cùng* các chữ với bản tin thì không có gì để bắt cặp. Bạn tiêm hai RNA ấy vào hai nhóm giun. Bạn chờ đợi gì ở mỗi nhóm?
2. Một RNA nhỏ dài 22 chữ chỉ bắt cặp với bản tin ở 8 chữ. Như vậy có đủ để tìm đúng bản tin giữa hàng nghìn bản tin không?

@sec:two-strands-better-than-one trả lời câu thứ nhất, và @sec:how-a-microrna-finds-its-message câu thứ hai.
