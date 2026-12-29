---
title: Nơi polymerase ngồi xuống
source: content/G2-molecular-biology/05-transcription/03-where-the-polymerase-sits-down.md
source_hash: "aa82b4a6"
translator: agent:g2-ch05
reviewed_by: ""
---

Hãy đặt một RNA polymerase lên một đoạn DNA trong ống nghiệm, rồi thêm một enzyme cắt DNA. DNA bị băm thành mẩu vụn, trừ chỗ polymerase đang ngồi. Dưới thân nó, một đoạn còn sót lại. Rửa protein đi, và bạn cầm trong tay đúng đoạn mà nó đã ngồi lên.

David Pribnow làm điều này năm 1975 với một chỗ bắt đầu trên DNA của phage T7. Đoạn ấy dài 41 đến 43 cặp base, và chữ đầu tiên của bản tin nằm bên trong nó [@pribnow1975]. Pribnow đọc trình tự của nó và đặt nó cạnh vài chỗ bắt đầu khác đã biết. Bảy chữ trông rất giống nhau ở tất cả, hơi trước chữ đầu tiên của RNA.

## Đếm từ chỗ bắt đầu

Ta cần một cách gọi tên các chỗ. Base đầu tiên của bản tin là vị trí 1. Base trước nó là vị trí -1, và không có vị trí 0. Những vị trí mang dấu trừ nằm ở *thượng nguồn*, bên mà polymerase đi tới. Những vị trí mang dấu cộng nằm ở *hạ nguồn*, bên mà nó đi về. Mọi điều này nói về mạch mã hoá.

::: definition def:g2-05-promoter (Promoter) {lean="none: a term of molecular biology"}
**Promoter** là một đoạn DNA nơi RNA polymerase gắn vào và bắt đầu làm RNA, ở một chỗ cố định và theo một chiều cố định.
:::

Ở *E. coli*, hai đoạn ngắn của promoter giống nhau ở nhiều gene. Một đoạn nằm trước chỗ bắt đầu khoảng mười base và gọi là *hộp -10*. Đoạn kia nằm trước chỗ bắt đầu khoảng 35 base và là *hộp -35*. Promoter không được chép vào bản tin, trừ vài chữ sau vị trí 1.

## Tám promoter thật

@fig:g2-05-promoter-table cho thấy tám chỗ bắt đầu của *E. coli* từ một bảng công khai. Trong đó có một gene cho RNA ribosome, một gene cho RNA vận chuyển, và các gene cho đường lactose, sẽ trở lại ở Chương 10.

::: figure fig:g2-05-promoter-table {fig=g2-05-promoter-table width=1 alt="Tám hàng chữ nhỏ, mỗi hàng một promoter: lexA, recA, rrnAB P1, trp, str, tyrT, lac P1 và thr. Mỗi hàng chạy từ vị trí -40 đến vị trí 5. Trong mỗi hàng, hai nhóm sáu chữ nằm trên nền xanh lam nhạt, một nhóm gần vị trí -35 và một nhóm gần vị trí -10. Các chữ trùng với từ chung đứng trên nền đậm hơn. Dưới các hàng là hai từ chung TTGACA và TATAAT."}
Tám promoter của *E. coli*, mạch mã hoá, đầu 5' ở bên trái, từ bảng của Harley và cộng sự [@harley1990]. Các ô màu đánh dấu cặp hộp trùng nhiều nhất với các từ chung theo quy tắc của chúng tôi. Ô đậm là trùng, ô nhạt là không trùng.
:::

Có chữ nào mà cả tám hàng đều có ở cùng một chỗ của hộp không? Có hàng nào có cả hai từ không lỗi nào không? *trp* có hộp -35 hoàn hảo và hộp -10 kém. Ở hàng thứ hai thì ngược lại: hộp -10 hoàn hảo, còn hộp -35 có một lỗi.

Vậy "các từ chung" là gì? Hãy đếm. @fig:g2-05-column-counts cho thấy kết quả.

## Chữ hay gặp nhất ở mỗi chỗ

::: figure fig:g2-05-column-counts {fig=g2-05-column-counts width=1 alt="Một biểu đồ có 57 cột, mỗi cột cho một vị trí từ -50 đến 7. Chiều cao là số promoter, trong 53, có base hay gặp nhất ở vị trí ấy. Phần lớn các cột cao từ 16 đến 26. Ba cột ở các vị trí -36, -35 và -34 cao 42 hoặc 43 và mang các chữ T, T và G. Quanh vị trí -10, một nhóm cột cao khoảng 30, với các chữ A và T."}
Base hay gặp nhất có mặt bao nhiêu lần ở mỗi vị trí, trong 53 promoter. Chỉ do ngẫu nhiên, số lớn nhất trong bốn số đếm sẽ vào khoảng 16 đến 20. Bảng được xếp sao cho các hộp -35 nằm thẳng hàng, và điều này làm ba cột cao thêm cao.
:::

Hãy đặt 53 promoter của bảng dưới nhau và đếm từng cột. Ở phần lớn các cột, bốn chữ lẫn lộn. Ở hai vùng, một chữ dẫn đầu. Quanh vị trí -35 là TTG rồi, yếu hơn, ACA. Quanh vị trí -10 là hỗn hợp của A và T, vì hộp ấy không nằm cách chỗ bắt đầu một khoảng như nhau ở mọi gene.

Bây giờ hãy trượt từng promoter sao cho hộp -10 của nó nằm dưới các hộp khác, rồi đếm lại. Hộp đọc là T A T A A T, với 43, 46, 32, 38, 33 và 47 trên 53 cho sáu chữ.

::: definition def:g2-05-consensus (Trình tự liên ứng) {lean="none: a term of molecular biology"}
**Trình tự liên ứng** cho biết, ở mỗi vị trí, chữ hay gặp nhất tại đó trong một tập hợp trình tự cùng làm một việc.
:::

Với các chỗ bắt đầu của *E. coli*, đó là TTGACA, rồi 17 chữ khác, rồi TATAAT. Trong một bảng gồm 263 promoter, Calvin Harley và Robert Reynolds thấy 16 đến 18 chữ giữa hai hộp ở 92 phần trăm [@harley1987].

Trình tự liên ứng là một trung bình, và không gene nào buộc phải có nó. Trong 53 promoter của chúng ta, không promoter nào có đủ mười hai chữ. Bốn promoter tốt nhất có mười một, và trung bình là 8,5. Điều này trả lời tiên đoán thứ hai của bạn: không chỗ nào.

## Các hộp có cần thiết không?

Giống nhau là một gợi ý chứ chưa phải bằng chứng. Phép thử tốt hơn là đổi một chữ và xem điều gì xảy ra. Năm 1983, Diane Hawley và William McClure gom lại 98 đột biến như thế từ nhiều phòng thí nghiệm [@hawley1983]. Những đột biến làm gene được đọc ít đi khiến các hộp *ít* giống trình tự liên ứng hơn. Những đột biến làm gene được đọc nhiều lên khiến chúng *giống* hơn. Trừ vài ngoại lệ, các chữ ngoài hai hộp không quan trọng.

Sau đó Martha Mulligan và cộng sự biến sự giống nhau thành điểm số. Họ đo trong ống nghiệm xem polymerase bám vào nhiều promoter nhanh đến mức nào. Các tốc độ trải trên một khoảng gấp mười nghìn lần, và điểm số đoán trước chúng với sai lệch khoảng bốn lần [@mulligan1984]. Có gene được đọc mỗi giây một lần và có gene chỉ một lần trong một thế hệ, và một phần khác biệt nằm trong những chữ này.

::: principle prin:g2-05-strength (Các hộp quyết định một gene được đọc bao nhiêu lần) {scope="promoter của vi khuẩn dùng yếu tố sigma chính" evidence=ev:g2-05-boxes-not-enough}
Hai hộp và khoảng cách giữa chúng càng gần trình tự liên ứng thì polymerase càng khởi đầu ở đó thường xuyên, nếu không có gì khác giúp hay cản nó.
:::

## Bây giờ bạn hãy thử

Quy tắc của chúng tôi cho một điểm với mỗi chữ trùng TTGACA và một điểm với mỗi chữ trùng TATAAT. Vậy một cặp hộp có từ 0 đến 12 điểm.

::: lab lab:g2-05-find-the-boxes (Tìm các hộp) {kind=data data=ecoli-promoters minutes=40}
*Câu hỏi.* Bạn có phân biệt được một promoter với một đoạn bất kì khác của cùng hệ gene nhờ hai hộp của nó không?

*Tiên đoán của bạn.* Dưới đây là sáu đoạn. Ba đoạn là promoter, và ba đoạn được bốc ngẫu nhiên từ hệ gene. Bạn sẽ đoán đúng bao nhiêu?

```text
P1  CCGTTTATTTTTTCTACCCATATCCTTGAAGCGGTGTTATAATGCCGCGCCCTCGAT
P2  AAATGGCGGTAACGGCGAGCAATTCTTTTGGGGAGTGCGCCGACTTGTGCAACAGTT
P3  TCCAGTATAATTTGTTGGCATAATTAAGTACGACGAGTAAAATTACATACCTGCCCG
P4  TGAATCTCAACCGCTTCGACCTCGCCATGCTGAAACCGTTTATGCCAGAAACCACTC
P5  AGGGGCAAGGAGGATGGAAAGAGGTTGCCGTATAAAGAAACTAGAGTCCGTTTAGGT
P6  GGCTTGCGACATTCCTGACAACGTCAGGGCAGCCAAACCGGCTTTCAGCACCTGGCG
```

Mỗi đoạn có 57 chữ, từ 5' đến 3'. Trong một promoter, chữ thứ 51 sẽ là vị trí 1.

*Bạn cần* một băng giấy có hai cửa sổ, mỗi cửa sổ sáu chữ, cách nhau 17 chữ. Viết TTGACA dưới cửa sổ thứ nhất và TATAAT dưới cửa sổ thứ hai.

*Cách làm.*

1. Đặt băng giấy lên P1 sao cho cửa sổ thứ hai bắt đầu ở chữ thứ 34. Đếm các chữ trùng trong cả hai cửa sổ.
2. Dịch băng giấy một chữ và đếm lại, cho tới khi cửa sổ thứ hai bắt đầu ở chữ thứ 43.
3. Làm như thế với các băng giấy có 15, 16, 18 và 19 chữ giữa hai cửa sổ. Ghi lại điểm cao nhất.
4. Làm điều này với năm đoạn còn lại. Rồi nêu ba đoạn mà bạn cho là promoter.
5. Mở thư mục dữ liệu. Tệp `scores.csv` cho biết bao nhiêu trong 53 promoter và bao nhiêu trong 10 000 đoạn ngẫu nhiên có mỗi mức điểm. Vẽ cả hai dưới dạng phần của tổng.

*Điều gì có thể sai.* Bạn thử 50 chỗ đặt trên mỗi đoạn và giữ chỗ tốt nhất. Vậy ngay cả một đoạn ngẫu nhiên cũng được điểm khá. Bảng này được lập vào những năm 1980 từ những gene mà người ta nghiên cứu, và chúng thường là những gene được đọc nhiều.

*Tiếp theo.* Tìm một quy tắc tốt hơn. Bạn sẽ kiểm tra nó thế nào mà không tự lừa mình?
:::

## Các con số nói gì

Các điểm là 9, 4, 10, 7, 7 và 6. P1 đứng trước các gene của ribosome, và P3 đứng trước một gene sửa chữa DNA. P2, P4 và P6 là các đoạn ngẫu nhiên. P5 là một promoter thật, của các gene cho đường maltose, và nó có cùng điểm với đoạn ngẫu nhiên P4.

::: evidence ev:g2-05-boxes-not-enough (Hai hộp có đủ không?)
*Câu hỏi.* Một cặp hộp tốt có phân biệt được promoter với DNA khác của *E. coli* không?

*Phương pháp.* Một chương trình của cuốn sách này cho mỗi promoter trong 53 promoter điểm cao nhất của nó, với 15 đến 19 chữ giữa hai hộp. Nó làm như thế với 10 000 đoạn dài bằng nhau từ những chỗ ngẫu nhiên trong hệ gene của chủng K-12 [@harley1990; @blattner1997].

*Đối chứng.* Các chữ của mỗi promoter được xáo trộn rồi cho điểm lại. Trung bình giảm từ 8,5 xuống 6,6. Vậy điểm số không chỉ do tỉ lệ các chữ mà có.

*Kết quả.* Các promoter có trung bình 8,5 điểm, các đoạn ngẫu nhiên 6,2. Có 28 trong 53 promoter và 161 trong 10 000 đoạn ngẫu nhiên đạt chín điểm trở lên.

*Loại trừ.* Rằng hai hộp không cho biết gì. Nó cũng loại trừ rằng chúng cho biết tất cả.

*Còn bỏ ngỏ.* Nửa thông tin còn lại là gì. Chương trình không thấy được điều mà một protein sờ thấy.
:::

Phần các đoạn ngẫu nhiên nghe thì nhỏ. Nhưng một hệ gene thì dài.

::: estimate est:g2-05-chance-boxes (Bao nhiêu hộp tốt nằm trong hệ gene do ngẫu nhiên?)
Hệ gene của K-12 có 4 641 652 cặp base. Đọc trên cả hai mạch, nó có khoảng 9 300 000 chỗ mà một hộp -10 có thể bắt đầu. Một đoạn ngẫu nhiên thử mười chỗ trong số đó, và 1,6 phần trăm số đoạn đạt chín điểm. Vậy ta chờ đợi khoảng $9300000/10 \times 0.016 = 14900$ cặp tốt.

Chương trình đếm từng cặp một: 14 257. Hệ gene có chừng 4 000 gene.
:::

Vậy polymerase gặp nhiều địa chỉ giả hơn địa chỉ thật. Làm sao một tế bào sống được với điều đó? Có vài thứ giúp, và đây là ba thứ.

- Những chữ khác cũng có phần. Một số promoter có một đoạn giàu A và T trước hộp -35, và số khác có thêm hai chữ trước hộp -10 [@saecker2011]. Điểm số của chúng ta không biết đến chúng.
- Những protein ngồi trên DNA có thể giữ polymerase ở ngoài một chỗ. Chương 10, Điều hoà gene ở vi khuẩn, có các ví dụ.
- Một RNA không có ribosome nào trên mình có thể bị kết thúc sớm. @sec:start-grow-and-stop kể điều đó xảy ra thế nào.

Và còn một câu đố lớn hơn. Tự mình thì polymerase hoàn toàn không thấy các hộp.

::: check chk:g2-05-place-names
Có bao nhiêu base từ vị trí -3 đến vị trí 3, tính cả hai vị trí ấy?
:::

::: check chk:g2-05-up-or-down
Một đột biến đổi hộp -10 của một gene từ TATGAT thành TATAAT. Bạn chờ đợi điều gì cho việc đọc gene ấy? Còn từ TATGAT thành CATGAT?
:::

::: check chk:g2-05-friend-finds
Một người bạn tìm thấy TTGACA, 17 chữ và TATAAT ở giữa một gene và nói: "Ở đây có một gene thứ hai bắt đầu." Bạn trả lời gì?
:::
