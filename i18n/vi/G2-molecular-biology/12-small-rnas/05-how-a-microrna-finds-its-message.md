---
title: Một microRNA tìm bản tin của nó thế nào
source: content/G2-molecular-biology/12-small-rnas/05-how-a-microrna-finds-its-message.md
source_hash: "700139f5"
translator: agent:g2-ch12
reviewed_by: ""
---

Hãy đặt *lin-4* cạnh các chỗ của nó trên bản tin *lin-14*, và có điều gì đó lạ. Ở giữa, các chữ không khớp. Nhưng các chữ đầu tiên của *lin-4*, tính từ đầu 5', gần như lần nào cũng khớp. Khi đã có nhiều microRNA và cả những hệ gene để dò, điều này trở thành quy tắc.

## Tám chữ làm phần lớn công việc

Ở động vật, các chữ từ 2 đến 7 của một microRNA là quan trọng nhất. Một bản tin bắt cặp với sáu chữ này, và tốt nhất là thêm một hai chữ bên cạnh, thì có thể là một đích. Phần còn lại của microRNA có bắt cặp hay không cũng được [@bartel2009].

::: definition def:g2-12-seed (Vùng hạt giống) {lean="none: a term of biology"}
**Vùng hạt giống của microRNA** (seed) là các chữ từ 2 đến 7 của nó, đếm từ đầu 5'. Một chỗ trên bản tin bắt cặp với vùng hạt giống gọi là một *chỗ khớp hạt giống*.
:::

Bạn đã thấy lí do ở @fig:g2-12-argonaute. Argonaute chìa các chữ này ra, xếp chồng như những bậc cầu thang, nên bản tin gặp chúng trước tiên. Nếu chúng khớp, protein mở ra một chút và cho thêm phần bản tin vào. Nếu không, bản tin trượt đi tiếp.

Độ mạnh của một chỗ tăng theo chiều dài của nó. Chữ 8 cũng có thể bắt cặp. Một chữ A trên bản tin đối diện chữ 1 cũng giúp thêm, dù chữ 1 là chữ gì, vì Argonaute có một cái túi nhỏ cho chữ A này [@schirle2014].

| Loại chỗ | Bản tin có gì | Tác dụng lên bản tin |
| --- | --- | --- |
| 8 chữ | bắt cặp với 2 đến 8, và một A đối diện 1 | mạnh nhất |
| 7 chữ | bắt cặp với 2 đến 8 | kế tiếp |
| 7 chữ | bắt cặp với 2 đến 7, và một A đối diện 1 | yếu hơn |
| 6 chữ | bắt cặp với 2 đến 7 | yếu nhất |

Sáu chữ thì không nhiều. Ta hãy đếm.

::: example ex:g2-12-seed-by-chance (Ngẫu nhiên tạo ra một chỗ khớp hạt giống thường đến mức nào?)
Một bản tin có 1 604 chữ sau codon dừng, như *lin-14*. Hãy coi bốn chữ là thường gặp như nhau. *Bạn chờ đợi bao nhiêu chỗ khớp ngẫu nhiên với một vùng hạt giống 6 chữ đã cho?*

Có 1 599 chỗ mà 6 chữ có thể bắt đầu, và mỗi chỗ khớp với xác suất $1/4^{6} = 1/4096$. Vậy ta chờ đợi $1599/4096 = 0.39$ chỗ khớp.

*Điều rút ra.* Vậy trong ba bản tin dài như thế thì khoảng một bản tin có chỗ khớp với bất cứ vùng hạt giống nào bạn nêu ra, chẳng vì lí do gì cả. Với 7 chữ thì là $1598/16384 = 0.10$. Riêng một chỗ khớp là bằng chứng yếu. Ta cần một nhân chứng thứ hai.
:::

Nhân chứng thứ hai là thời gian. Nếu một chỗ có việc để làm, chọn lọc giữ các chữ của nó, trong khi các chữ xung quanh trôi dạt. Năm 2005, Benjamin Lewis, Christopher Burge và David Bartel so sánh phần cuối các bản tin của người, chuột nhắt, chuột cống, chó và gà. Các chỗ khớp hạt giống được giữ lại nhiều hơn hẳn những đoạn khác cùng chiều dài. Theo cách đếm của họ, hơn một phần ba tổng số gene của người được giữ làm đích của các microRNA [@lewis2005].

## Tự mình dò một bản tin thật

::: lab lab:g2-12-find-the-landing-places (Tìm các chỗ đậu của *lin-4*) {kind=data data=lin-4-and-lin-14 hazard=0 minutes=45}
*Câu hỏi.* *lin-4* có thể đậu ở đâu trên bản tin *lin-14*, và như vậy có nhiều hơn ngẫu nhiên không?

*Tiên đoán của bạn.* *lin-4* bắt đầu bằng 5'-UCCCUGAG-3', nên vùng hạt giống của nó là CCCUGA. Hãy viết sáu chữ bắt cặp với chúng, từ 5' đến 3'. Bạn chờ đợi bao nhiêu chỗ khớp ngẫu nhiên trong 360 chữ?

*Làm.* Đây là các chữ từ 801 đến 1 160 sau codon dừng của *lin-14* ở *C. elegans*, mỗi dòng 40 chữ [@ensembl2024].

| Dòng | Các chữ, từ 5' đến 3' |
| --- | --- |
| 801 | GUCAUUUUGAUUACACUCUCUUUUAAUCCAACUCAGGGAA |
| 841 | CCAAUUUUUUUUCUCAUUGAACUCAGGAAUUUCUUCUACC |
| 881 | UCAGGGAACCUACCUCAUCCACUUUUCAGUUGUUUGGGGC |
| 921 | CAAAUAUCUAUAUCCAAAGUAGUAGUCUACAAUUUAGUAU |
| 961 | UUUAUUAUUACCUCCCGCCGUUUUAGCUUUUAAUGUUAAA |
| 1 001 | AUCAGGAACUUUUGAAAAUGAUCUUCACCUCAUUCAGAAG |
| 1 041 | CAAAAAUCAGGCAUUUUCCAAAGAUUUUGAAAACACAUAA |
| 1 081 | ACCUCCUUCCAAGUCAAAACUCACAACCAACUCAGGGACC |
| 1 121 | UUUUUCUUACUUCUGUAUCACAAAAAUGAUUAUAUUUCUG |

1. Đánh dấu mỗi UCAGGG bằng một chấm đặc. Đây là những chỗ khớp trọn vùng hạt giống.
2. Đánh dấu mỗi UCAGG có chữ khác theo sau bằng một chấm rỗng. Hãy nhìn cả qua chỗ hết dòng.
3. Ghi lại mỗi chỗ bắt đầu ở đâu.
4. Làm như vậy với UACCUC, chỗ khớp với vùng hạt giống của *let-7*.

*Đối chứng.* Hãy dò sáu chữ do bạn tự chọn, chẳng hạn GACUUG, theo cùng cách.

*Suy nghĩ.* Bạn tìm thấy nhiều hơn mức ngẫu nhiên cho. Như vậy đã đủ để nói *lin-4* tác dụng ở từng chỗ ấy chưa? Bạn có thể hỏi nhân chứng thứ hai nào? (@fig:g2-12-seed-map có một nhân chứng.)
:::

::: figure fig:g2-12-seed-map {fig=g2-12-seed-map width=1 alt="Hai đường ngang màu cam, là phần cuối các bản tin lin-14 của hai loài giun, trên một thang từ 0 đến 1 600 chữ sau điểm dừng. Đường trên, Caenorhabditis elegans, có tám dấu từ 669 đến 1 112, và ba dấu trong đó tô đặc. Đường dưới, Caenorhabditis briggsae, có bảy dấu từ 686 đến 1 187, và ba dấu trong đó tô đặc. Các đường xám nối bảy dấu của đường trên với bảy dấu của đường dưới."}
Các chữ UCAGG và UCAGGG ở phần cuối bản tin *lin-14* của hai loài giun. Các số đếm chữ sau codon dừng. Các đường xám nối những chỗ đứng theo cùng thứ tự. Một chỗ của *C. elegans*, ở 1 047, không có bạn. Đường dưới cho thấy 1 400 chữ mà chúng tôi đã xem.
:::

Toàn bộ phần cuối bản tin *lin-14* của *C. elegans* có tám UCAGG. Ở *C. briggsae* có bảy, theo cùng thứ tự. Ngay cả việc chỗ nào có chữ G thứ ba theo sau cũng giống nhau. Chỗ thứ tám, ở 1 047, không có ở loài giun thứ hai. Đây là bảy yếu tố mà Wightman và cộng sự mô tả năm 1993. Chỗ lẻ loi rất có thể là do ngẫu nhiên.

Ở các chỗ có chấm rỗng, một trong ba chữ C của *lin-4* không tìm thấy G nào. Chữ C này phải phình ra, hoặc đứng không bắt cặp. Năm 1996, Ilho Ha, Wightman và Ruvkun thử riêng từng loại chỗ như vậy, và thấy rằng những chỗ có chỗ phình có thể hoạt động [@ha1996]. Trường hợp đầu tiên được tìm thấy lại là một ngoại lệ của quy tắc vùng hạt giống.

## Hai cách để mất một bản tin

Sau khi đậu xuống thì có gì xảy ra? Điều đó tuỳ hai bên khớp nhau tốt đến đâu.

::: evidence ev:g2-12-pairing-decides (RNA quyết định hay độ khớp quyết định?)
*Câu hỏi.* Các siRNA và microRNA làm những việc khác nhau vì chúng là những phân tử khác nhau phải không?

*Tiên đoán.* Nếu các phân tử khác nhau, một microRNA sẽ không bao giờ cắt bản tin. Nếu độ khớp quyết định, một microRNA sẽ cắt một đích bắt cặp với nó từ đầu đến cuối.

*Phương pháp.* György Hutvágner và Zamore dùng dịch chiết từ tế bào người. Các tế bào này có sẵn *let-7* của chúng. Hai tác giả cho dịch chiết một đích khớp trọn vẹn với *let-7* [@hutvagner2002].

*Đối chứng.* Các đích tự nhiên của *let-7* ở động vật chỉ bắt cặp với nó một phần, và người ta chưa thấy chúng bị cắt theo cách này.

*Kết quả.* Đích khớp trọn vẹn bị cắt, ở giữa, bởi chính *let-7* của tế bào. Một phức hợp cắt hết đích này đến đích khác.

*Loại trừ.* Rằng một microRNA không có khả năng dẫn tới một vết cắt.

*Còn bỏ ngỏ.* Thí nghiệm không cho thấy một mạch dẫn đường làm gì trên một đích chỉ bắt cặp một phần.
:::

::: compare cmp:g2-12-two-outcomes (Cùng một protein, hai kết quả)
| | Khớp toàn bộ | Khớp hạt giống |
| --- | --- | --- |
| Thường gặp ở | can thiệp RNA; các microRNA của thực vật | các microRNA của động vật |
| Số cặp | khoảng 21 | 6 đến 8, và thêm vài cặp |
| Argonaute làm gì | cắt bản tin | giữ chặt, và gọi các protein trợ giúp đến |
| Bản tin ra sao | hai nửa, chẳng bao lâu bị phân huỷ | mất đuôi và mũ, và được dịch mã ít hơn |
:::

Các protein trợ giúp cắt ngắn cái đuôi ở đầu 3' của bản tin. Một bản tin mất đuôi và mũ thì chẳng bao lâu bị phân huỷ, như bạn đã biết từ Chương 6, Hoàn thiện RNA. Khi người ta đo cùng lúc bản tin và protein của hàng nghìn gene, phần lớn lượng protein mất đi là đi kèm với bản tin mất đi. Phần còn lại là do dịch mã ít hơn [@bartel2018].

Tác dụng lớn đến đâu? Với phần lớn các đích thì nhỏ. Khi thêm một microRNA vào tế bào hoặc lấy nó đi, lượng của hàng trăm protein xê dịch, và phần lớn xê dịch chưa tới hai lần [@baek2008]. Đây không phải một công tắc. Nó giống nhiều quả cân nhỏ đặt lên nhiều bàn cân. Nhiều chỗ trên một bản tin cùng góp sức: nếu mỗi chỗ để lại 70 phần trăm, bảy chỗ để lại $0.70^{7} = 0.08$, tức một phần mười hai. Vậy một đích có nhiều chỗ, như *lin-14*, gần giống một công tắc.

## Một chữ, thêm thịt

Nếu một bản tin tình cờ có thêm một chỗ đậu thì sao? Cừu Texel có cơ bắp nặng. Nhóm của Michel Georges ở Bỉ lần theo một phần của điều này tới gene của *myostatin*, một protein kìm sự lớn lên của cơ. Phần mã hoá của gene này bình thường. Nhưng ở phần cuối của bản tin, một chữ G đã thành chữ A [@clop2006].

::: example ex:g2-12-texel (Chữ mới tạo ra cái gì?)
Ở cừu thường, phần cuối của bản tin myostatin có các chữ 5'-ACGUUCCA-3'. Ở cừu Texel, chữ G là chữ A. MicroRNA miR-206, có nhiều trong cơ, bắt đầu bằng 5'-UGGAAUGU-3'. *Có gì thay đổi?*

Hãy viết mạch bắt cặp với tám chữ của miR-206 từ 5' đến 3': ACAUUCCA. Đó chính là thứ bản tin của cừu Texel có. Ở cừu thường, một chữ không khớp, đối diện chữ 6 của vùng hạt giống.

*Kiểm lại.* Chỉ với một chữ, bản tin đi từ "không có chỗ nào" tới một chỗ thuộc loại mạnh nhất. Khi đó cơ làm ra ít myostatin hơn, và lớn lên nhiều hơn [@clop2006].
:::

Một chữ thay đổi ở phần gene không mã hoá gì đã làm con cừu nặng hơn. Phần cuối của một bản tin không phải là vật liệu chèn lót.

::: check chk:g2-12-write-the-seed
MicroRNA miR-165 của một loài cây bắt đầu bằng 5'-UCGGACCAGG-3'. Sáu chữ nào trên bản tin bắt cặp với các chữ từ 2 đến 7 của nó? Hãy viết chúng từ 5' đến 3'.
:::

::: check chk:g2-12-one-in-three
Một trang web liệt kê 5 000 bản tin của người có chỗ khớp sáu chữ với một microRNA và nói: "microRNA này điều khiển 5 000 gene". Bạn trả lời thế nào?
:::
