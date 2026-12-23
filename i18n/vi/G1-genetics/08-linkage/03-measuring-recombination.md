---
title: Đo sự tái tổ hợp
source: content/G1-genetics/08-linkage/03-measuring-recombination.md
source_hash: 9d30d07a
translator: agent:g1-c1-08
reviewed_by: ""
---

Một trao đổi chéo giữa hai gene là một sự kiện ngẫu nhiên. Trong bất kì một lần giảm phân nào nó hoặc rơi vào giữa chúng hoặc không. Bạn không thể xem một lần giảm phân đơn lẻ mà học được nhiều. Nhưng qua hàng nghìn lần, tỉ phần mang một trao đổi chéo lắng xuống một con số ổn định, và con số đó là cái bạn muốn. Nó được đọc thẳng từ một phép đếm đời con, nếu phép lai được bố trí sao cho mỗi đời con cho thấy giao tử đã tạo ra nó.

Phép lai phân tích làm đúng điều đó. Lai thể lai hai tính với một cây đồng hợp lặn cho cả hai gene. Bố mẹ lặn chỉ có thể cho một loại giao tử, mang cả hai allele lặn. Vậy kiểu hình của mỗi đời con được định hoàn toàn bởi giao tử từ thể lai hai tính. Mỗi đời con là một giao tử được làm cho nhìn thấy được. Chương 2 đã dùng phép lai phân tích để đọc một gene đơn lẻ; ở đây nó đọc hai gene liên kết cùng một lúc, và mỗi giao tử tái tổ hợp hiện ra thành một đời con tái tổ hợp.

::: definition def:g1-08-recombination-frequency (Tần số tái tổ hợp)
**Tần số tái tổ hợp** của hai gene là tỉ phần đời con là tái tổ hợp, đo từ một phép lai phân tích của một thể lai hai tính. Viết nó là
$$ \mathit{RF} = \frac{\text{number of recombinant offspring}}{\text{total number of offspring}}. $$
Nó là xác suất mà một trao đổi chéo rơi vào giữa hai gene trong một lần giảm phân, đọc từ một phép đếm. Nó là con số mà chương này biến thành một khoảng cách.
:::

Để dùng nó trước hết bạn đánh dấu các thể tái tổ hợp, điều cần tới cách sắp xếp trong thể lai hai tính, rồi cộng chúng lại và chia. Ví dụ làm trọn một trường hợp từ đầu đến cuối. Các phép đếm của nó là một minh họa làm sẵn, chọn để cho ra những con số tròn; chúng không phải một thí nghiệm thật.

::: example ex:g1-08-compute-rf (Tính một tần số tái tổ hợp)
Hai gene của ruồi giấm nằm trên cùng một nhiễm sắc thể: màu thân, với allele xám $B$ trội so với allele đen $b$, và cánh, với allele bình thường $V$ trội so với allele mảnh $v$. Một thể lai hai tính ở pha đồng, $BV\,/\,bv$, có màu xám cánh bình thường. Lai phân tích nó với một con ruồi đen, cánh mảnh, $bv\,/\,bv$. Giả sử phép lai cho ra 1000 đời con theo bốn lớp này.

| Kiểu hình | Giao tử từ thể lai hai tính | Số đếm | Lớp |
| --- | --- | --- | --- |
| xám, bình thường | $BV$ | 415 | kiểu bố mẹ |
| đen, mảnh | $bv$ | 405 | kiểu bố mẹ |
| xám, mảnh | $Bv$ | 92 | tái tổ hợp |
| đen, bình thường | $bV$ | 88 | tái tổ hợp |

Bố mẹ ở pha đồng, nên $BV$ và $bv$ là các kiểu bố mẹ và $Bv$ cùng $bV$ là các thể tái tổ hợp. Các thể tái tổ hợp đếm được $92 + 88 = 180$. Tần số tái tổ hợp là
$$ \mathit{RF} = \frac{180}{1000} = 0.18 = 18\%. $$
Để ý hai lớp bố mẹ xấp xỉ bằng nhau, 415 và 405, và hai lớp tái tổ hợp cũng vậy, 92 và 88. Sự xấp xỉ bằng nhau đó là dấu hiệu của một phép đếm sạch, và là một cảnh báo nếu nó lệch nhiều.
:::

Hình dạng của phép đếm này trả lời dự đoán thứ nhất của chương. Khi hai gene nằm sát nhau, một trao đổi chéo gần như không bao giờ rơi vào khe ngắn giữa chúng. Các lớp tái tổ hợp khi ấy hiếm, đôi khi không có cái nào cả trong một phép đếm hàng trăm, và tần số tái tổ hợp gần bằng không. Các gene gần giữ liên kết; các gene xa thì lỏng ra. Tần số tăng theo khe, đó là chủ đề của phần tiếp theo.

Dự đoán thứ hai đòi một trần, và có một trần chắc chắn ở một nửa. @fig:g1-08-rf-vs-distance sẽ cho thấy vì sao đường cong phẳng ra ở đó, nhưng lí do đủ ngắn để nêu ngay. Một trao đổi chéo chỉ dính tới hai trong bốn chromatid của một cặp. Nên ngay cả một lần giảm phân có trao đổi chéo giữa các gene vẫn gửi hai chromatid bố mẹ và hai chromatid tái tổ hợp vào các giao tử. Một trao đổi chéo cho một nửa là tái tổ hợp, không phải tất cả. Khi các gene nằm xa nhau, các trao đổi chéo giữa chúng trở nên phổ biến đến mức, và thường xuyên gập lại đến mức, các giao tử tái tổ hợp và bố mẹ ra với số lượng bằng nhau. Tần số tái tổ hợp khi ấy nằm ở 50 phần trăm và không leo cao hơn.

::: principle prin:g1-08-fifty-ceiling (Một tần số tái tổ hợp không bao giờ vượt quá một nửa) {scope="two genes followed through a test cross" evidence=ev:g1-08-sturtevant-map}
Một tần số tái tổ hợp nằm giữa 0 và 50 phần trăm. Nó gần 0 với các gene sát nhau đến mức một trao đổi chéo hiếm khi rơi vào giữa chúng. Nó đạt 50 phần trăm với các gene xa nhau đến mức, hoặc trên những nhiễm sắc thể khác nhau, allele của chúng ra với mọi tổ hợp đều nhau. Một tần số đo được trên 50 phần trăm nghĩa là một phép đếm sai, không phải một kết quả thật.
:::

Một tần số 50 phần trăm là dấu của phân li độc lập. Các gene trên những nhiễm sắc thể khác nhau cho ra nó, vì chúng thật sự phân li ngẫu nhiên. Nhưng các gene ở hai đầu của một nhiễm sắc thể dài cũng cho ra nó, vì các trao đổi chéo giữa chúng rất nhiều. Vậy một tần số tái tổ hợp bằng một nửa không thể phân biệt các gene liên-kết-nhưng-xa với các gene không liên kết. Chỉ những gene đủ gần để tái tổ hợp ở dưới một nửa mới để lộ sự liên kết của chúng qua một phép đếm. Đây là trần mà dự đoán thứ hai đòi hỏi: không phải 60 phần trăm, vốn không thể có, mà là 50.

::: figure fig:g1-08-testcross-classes {fig=g1-08-testcross-classes width=0.9 alt="Một biểu đồ thanh với bốn thanh dọc cho bốn lớp của một phép lai phân tích. Từ trái sang phải: xám bình thường ở độ cao 415 và đen mảnh ở độ cao 405 thì cao và ghi là kiểu bố mẹ; xám mảnh ở độ cao 92 và đen bình thường ở độ cao 88 thì ngắn và ghi là tái tổ hợp. Trục dọc là số đời con từ 0 tới 500. Một dấu ngoặc trên hai thanh ngắn ghi là thể tái tổ hợp, 180 trong 1000, tần số tái tổ hợp 18 phần trăm. Một ghi chú viết: một minh họa làm sẵn, không phải một phép đếm thật."}
Bốn lớp của phép lai phân tích làm sẵn. Hai lớp bố mẹ đứng cao hẳn trên hai lớp tái tổ hợp. Các thể tái tổ hợp, 180 trong 1000, cho một tần số tái tổ hợp 18 phần trăm. Hai thanh bố mẹ xấp xỉ bằng nhau về độ cao, và hai thanh tái tổ hợp cũng vậy, vì một trao đổi chéo tạo mỗi cặp cùng một lúc.
:::

::: check chk:g1-08-read-rf
Một phép lai phân tích của một thể lai hai tính ở pha đồng cho 340 đời con kiểu bố mẹ và 60 đời con tái tổ hợp. Tần số tái tổ hợp là bao nhiêu? Hãy trình bày phép chia.
:::

::: check chk:g1-08-near-zero
Hai gene cho một tần số tái tổ hợp gần bằng không trong một phép lai phân tích lớn. Điều này nói gì về việc chúng nằm xa nhau đến đâu trên nhiễm sắc thể? Một tần số gần 50 phần trăm nói gì?
:::

::: check chk:g1-08-no-sixty
Một bạn cùng lớp báo cáo một tần số tái tổ hợp 60 phần trăm. Không cần nhìn dữ liệu, bạn có thể nói phép đếm sai. Vì sao? Giá trị cao nhất mà một tần số tái tổ hợp có thể nhận là bao nhiêu, và giá trị đó nghĩa là gì?
:::
