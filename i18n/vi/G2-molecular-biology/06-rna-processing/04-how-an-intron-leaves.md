---
title: Một intron rời đi thế nào
source: content/G2-molecular-biology/06-rna-processing/04-how-an-intron-leaves.md
source_hash: "d42fa0cf"
translator: agent:g2-ch06
reviewed_by: ""
---

Một bản gel nằm trên một tấm phim. RNA mang nhãn phóng xạ đã chạy qua nó, các mảnh ngắn ở trước, các mảnh dài ở sau. Có một vạch không ai hiểu nổi. Trên bản gel lỗ nhỏ, nó tụt lại tít phía sau, cứ như một RNA dài. Trên bản gel lỗ to, nó chạy vượt lên trước những hàng xóm cũ. Một sợi thẳng không cư xử như thế. Có gì đó trong ống nghiệm đã làm ra một RNA mang một *hình dạng* khác.

Vạch ấy là một intron đang trên đường rời đi.

## Hai nhát cắt và một mối nối thì khó

Kế hoạch đơn giản nhất là thế này. Nước cắt RNA ở phía trước và phía sau intron, intron rơi ra, và một enzyme khâu hai đầu lại.

Có hai điều rắc rối. Sau nhát cắt đầu tiên, không gì giữ hai exon ở gần nhau. Và nối hai đầu RNA thì tốn năng lượng.

Tế bào làm theo cách khác. Tập F3 đã cho thấy một ester đổi bạn cặp ra sao. Một nhóm OH tấn công carbon hoặc phosphorus của ester, một liên kết mới hình thành, và bạn cũ rời đi. Một ester mất đi, một ester sinh ra, và tính gộp lại thì không phải trả năng lượng. Phép đổi chỗ này là *phản ứng chuyển ester* (transesterification). Một mạch RNA là một dãy ester phosphate, và mỗi đường của nó mang một nhóm OH trên carbon 2'. Vậy mọi thứ mà một phép đổi chỗ cần đều có sẵn trong RNA.

## Ba chỗ quan trọng

So sánh nhiều intron, bạn thấy chúng khác nhau hầu như ở mọi nơi. Có ba chỗ gần như giữ nguyên.

- Intron bắt đầu bằng GU. Các nhà sinh học gọi ranh giới này là *vị trí cắt nối 5'*.
- Intron kết thúc bằng AG. Ranh giới này là *vị trí cắt nối 3'*.
- Bên trong intron, thường cách đầu cuối 20 đến 40 base, có chữ A của *điểm nhánh*. Các chữ quanh nó thay đổi ở động vật.

Richard Breathnach, Pierre Chambon và các cộng sự ghi nhận hai chỗ đầu vào năm 1978, khi người ta mới biết một nhúm intron [@breathnach1978]. Trong DNA, người ta đọc là GT và AG.

::: principle prin:g2-06-gt-ag (Quy tắc GT và AG) {scope="intron của các bản tin trong tế bào có nhân, do thể cắt nối chính lấy ra" evidence=ev:g2-06-two-steps}
Trên mạch mã hoá của DNA, một intron của bản tin bắt đầu bằng GT và kết thúc bằng AG.

*Ngoại lệ.* Trong một nghiên cứu ở thú, 98,7 phần trăm của 22 489 cặp ranh giới đã kiểm tra có GT và AG. Phần lớn số còn lại có GC và AG, và một số ít có AT và AC [@burset2000]. Những intron tự cắt mình ra, ở @sec:machine-that-splices, theo những quy tắc khác.
:::

Một ranh giới cần có quy tắc này, nhưng như vậy chưa đủ. Beta-globin có 1 608 chữ từ chỗ bắt đầu bản tin đến chỗ kết thúc. Trong đoạn ấy GT xuất hiện 87 lần và AG 81 lần, và mỗi loại chỉ có hai chỗ được dùng. Thứ đánh dấu các chỗ thật là một trình tự dài hơn quanh chúng.

## Hai bước

Hãy theo các mũi tên của @fig:g2-06-two-steps trong khi đọc các bước.

::: mechanism mech:g2-06-splicing (Hai phép đổi chỗ lấy một intron ra)
1. **A nhánh tấn công.** Nhóm OH 2' của A nhánh tấn công phosphorus ở vị trí cắt nối 5'. Oxygen của chữ A tạo liên kết với nó, và nucleotide cuối của exon 1 rời đi cùng oxygen 3' của mình. Bây giờ exon 1 kết thúc bằng một nhóm OH 3' tự do. Đầu của intron treo trên chữ A, và intron là một cái vòng có đuôi, giống *thòng lọng* (lariat), sợi dây người chăn bò dùng để bắt bê.
2. **Exon tấn công.** Nhóm OH 3' mới của exon 1 tấn công phosphorus ở vị trí cắt nối 3'. Hai exon giờ được nối bằng một mối nối thông thường từ 3' đến 5'. Intron rời đi, vẫn là thòng lọng, với một nhóm OH 3' ở cuối đuôi.
3. **Dọn dẹp.** Một enzyme mở vòng ở chỗ nhánh, và những enzyme khác tháo rời intron. Các nucleotide của nó có thể được dùng lại.

::: figure fig:g2-06-two-steps {fig=g2-06-two-steps width=1 alt="Bốn ô. Ô a: exon 1 và exon 2 là hai hộp cam với một đường mảnh ở giữa; phosphate 1 đứng ở cuối exon 1 và phosphate 2 đứng trước exon 2. Một mũi tên đỏ chạy từ nhóm OH của một base A trên đường mảnh đến phosphate 1. Ô b: đường mảnh giờ là một vòng khép lại ở chữ A qua phosphate 1, với một cái đuôi nối đến exon 2. Một mũi tên đỏ chạy từ nhóm OH ở đầu tự do của exon 1 đến phosphate 2. Ô c: hai exon được nối qua phosphate 2, còn vòng với cái đuôi ngắn thì tự do. Ô d: một nguyên tử oxygen tấn công một nguyên tử phosphorus, và một nguyên tử oxygen khác rời nó."}
Hãy theo dõi hai phosphate có đánh số. (a) và (b) Mỗi mũi tên đỏ bắt đầu ở một nhóm OH và kết thúc ở phosphorus mà nó tấn công. (c) Phosphate 1 đã sang chỗ nhánh, và phosphate 2 nối hai exon. (d) Bước thứ nhất nhìn gần. Các mũi tên cho thấy các cặp electron, như ở Tập F3. Một proton rời nhóm OH tấn công; nó không được vẽ.
:::
:::

::: definition def:g2-06-splicing (Cắt nối RNA) {lean="none: a chemical process"}
**Cắt nối RNA** là việc lấy các intron ra khỏi một RNA tiền thân và nối các exon ở hai bên lại.
:::

::: example ex:g2-06-bond-count (Đếm các liên kết)
*Khi một intron rời đi, bao nhiêu liên kết giữa phosphorus và oxygen bị bẻ gãy và được tạo ra?*

Bước 1 bẻ gãy một liên kết (exon 1 với phosphate 1) và tạo một liên kết (A nhánh với phosphate 1). Bước 2 bẻ gãy một liên kết (intron với phosphate 2) và tạo một liên kết (exon 1 với phosphate 2). Tổng cộng: hai bị bẻ gãy, hai được tạo ra.

*Từ đó suy ra gì?* Các liên kết trước và sau thuộc cùng một loại. Vậy bản thân phần hoá học chạy trên mặt bằng: nó không cho nhiều năng lượng mà cũng không lấy nhiều. Nhưng việc cắt nối trong tế bào lại dùng ATP. Bạn sẽ thấy ở @sec:machine-that-splices ATP đi đâu.
:::

## Cái thòng lọng bị bắt thế nào

::: evidence ev:g2-06-two-steps (Các nhát cắt xảy ra theo thứ tự nào, và vòng khép lại ở đâu?)
*Câu hỏi.* Một intron bị cắt ở cả hai đầu cùng lúc, hay ở một đầu trước? Và cái gì cho nó hình dạng lạ lùng ấy?

*Tiên đoán.* Nếu ranh giới 5' bị cắt trước, exon 1 tự do sẽ xuất hiện trước các exon đã nối, cùng với một mảnh gồm intron và exon 2. Nếu ranh giới 3' bị cắt trước, sẽ có exon 2 tự do. Nếu cả hai bị cắt cùng lúc, sẽ không thấy những mảnh dở dang như thế.

*Phương pháp.* Barbara Ruskin, Michael Green và các cộng sự làm trong ống nghiệm một RNA tiền thân phóng xạ, có hai exon đầu của beta-globin người và intron ở giữa. Họ thêm một dịch chiết từ tế bào người và lấy mẫu theo thời gian [@ruskin1984]. Richard Padgett, Phillip Sharp và các cộng sự làm tương tự với một RNA của adenovirus [@padgett1984].

*Đối chứng.* Một ống không có dịch chiết, hoặc đặt trên đá, nơi không có gì thay đổi. Những enzyme cắt RNA ở các chữ đã biết cho thấy mảnh nào là mảnh nào.

*Kết quả.* Exon 1 tự do đến trước, cùng với mảnh gồm intron và exon 2. Các exon đã nối và intron tự do đến sau, cả hai cùng lúc. Trên các bản gel, intron chạy không giống RNA thẳng nào. Nucleotide đầu tiên của nó được nối với carbon 2' của một chữ A, cách đầu cuối của nó 28 đến 37 base.

*Loại trừ.* Nhát cắt cùng lúc ở hai đầu, và nhát cắt ở ranh giới 3' trước.

*Còn bỏ ngỏ.* Nhãn phóng xạ còn cho thấy phosphate giữa hai exon đã nối chính là phosphate từng đứng ở vị trí cắt nối 3'. Đó là phosphate 2 trong @fig:g2-06-two-steps, đúng như hai phép đổi chỗ đòi hỏi. Thí nghiệm không nói phần nào của dịch chiết làm công việc này.
:::

Chữ A ở chỗ nhánh có ba láng giềng thay vì hai. Một enzyme cắt các mối nối thông thường không tách được nó khỏi chúng. Vì vậy khi một thòng lọng bị cắt thành từng nucleotide, còn lại một mảnh gồm ba nucleotide, và chính mảnh này đã làm lộ chỗ nhánh.

::: check chk:g2-06-no-branch-oh
Bằng hoá học, bạn làm ra một RNA tiền thân có A nhánh thiếu nhóm OH 2' và mang một hydrogen ở chỗ ấy. Mọi chỗ khác đều bình thường. Bạn chờ đợi những sản phẩm nào trong dịch chiết?
:::

::: check chk:g2-06-which-phosphate
Một RNA tiền thân có một phosphate phóng xạ, ở vị trí cắt nối 5' giữa exon 1 và intron. Sau cả hai bước, nhãn nằm trong sản phẩm nào?
:::
