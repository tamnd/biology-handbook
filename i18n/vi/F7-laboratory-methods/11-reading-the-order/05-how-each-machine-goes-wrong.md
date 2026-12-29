---
title: Mỗi cái máy sai theo cách nào
source: content/F7-laboratory-methods/11-reading-the-order/05-how-each-machine-goes-wrong.md
source_hash: "d5571a63"
translator: agent:f7-ch11
reviewed_by: ""
---

Hãy đặt một đoạn đọc cạnh trình tự mà nó phải có. Ở chỗ chúng khác nhau, chỉ có ba điều có thể đã xảy ra. Một chữ đã bị *đổi*, một chữ đã bị *mất*, hoặc một chữ đã được *thêm*.

```text
known     ACGTTTTTTCAGA
changed   ACGTTTTTTCGGA
lost      ACGTTTTT-CAGA
```

(Trong khung: *known* là trình tự đã biết, *changed* là đổi chữ, *lost* là mất chữ.) Một chữ bị đổi làm hỏng một chỗ. Một chữ bị mất làm xê dịch mọi chữ theo sau. Trong một gene, nơi cứ ba chữ ứng với một amino acid, toàn bộ đoạn văn sau chỗ lệch bị đọc sai. Chữ mất và chữ thêm được gọi chung là *chỗ lệch*. Vậy với mỗi cái máy bạn cần hai con số chứ không phải một: nó đổi chữ thường xuyên đến đâu, và nó tạo ra chỗ lệch thường xuyên đến đâu. Và bạn cần biết *ở chỗ nào*.

## Đếm chúng

Muốn đếm thì cần một DNA có trình tự đã biết. Với nấm men bánh mì, có một DNA như thế: chủng S288C, với hệ gene đã được đọc từ lâu và được sửa dần từ đó [@ensemblf7ch11]. Một phòng thí nghiệm cho DNA của chủng này vào hai cái máy, một máy cho đoạn đọc ngắn và một máy dùng lỗ nano [@enaf7ch11]. Chúng tôi lấy những đoạn đọc đầu tiên của mỗi tệp, đặt chúng dọc theo hệ gene đã biết, và đếm.

::: example ex:f7-11-count-errors (Từ số đếm đến tỉ lệ)
Ở các đoạn đọc ngắn, chúng tôi đã so 25 904 293 chữ, và 34 309 chữ trong đó bị đổi. Tỉ lệ là $34309/25904293 = 0.001324$, tức là 13,2 trong 10 000 chữ. Ở các đoạn đọc qua lỗ, 5 181 trong 2 719 483 chữ bị đổi. Đó là $5181/2719483 = 0.001905$, tức là 19,1 trong 10 000.

Giờ đến các chỗ lệch. Ở các đoạn đọc ngắn có $170 + 115 + 135 + 59 = 479$ chữ mất hay thêm, 0,18 trong 10 000. Ở các đoạn đọc qua lỗ có $1362 + 785 + 1286 + 855 = 4288$ chỗ lệch, 15,8 trong 10 000. Với cùng số chữ, đó là nhiều gấp 85 lần.
:::

@fig:f7-11-error-map (a) đặt các con số lên một bản đồ. Hàng thứ ba dành cho các đoạn đọc vòng tròn. Các con số của nó lấy từ bài báo năm 2019 [@wenger2019].

::: figure fig:f7-11-error-map {fig=f7-11-error-map width=1 alt="(a) Một bảng các chấm, số lỗi trên 10 000 chữ. Đoạn đọc ngắn: đổi chữ 13,2, lệch trong dãy 0,11, lệch khác 0,07. Đoạn đọc vòng tròn: đổi chữ 0,8, lệch trong dãy 21,0, lệch khác 1,0. Đoạn đọc qua lỗ nano: đổi chữ 19,1, lệch trong dãy 7,9, lệch khác 7,9. (b) Đoạn đọc dài qua lỗ nano: phần các dãy có độ dài sai, tính bằng phần trăm, theo độ dài của dãy. Nó nằm gần 0 đến 5 chữ, ở 18 với 10 chữ và ở 65 với 12 chữ."}
Bản đồ các lỗi, cột mốc của chương. (a) Diện tích một chấm là số lỗi trên 10 000 chữ. Ngắn và lỗ nano: chúng tôi đếm trong các đoạn đọc nấm men được công bố năm 2026. Vòng tròn: DNA người, 2019. (b) Những dãy của một chữ mà các đoạn đọc qua lỗ cho độ dài sai, từ cùng các đoạn đọc nấm men.
:::

Hãy đọc bản đồ theo hàng. *Đoạn đọc ngắn đổi chữ* và gần như không tạo ra chỗ lệch. *Đoạn đọc vòng tròn tạo ra chỗ lệch*, và gần như tất cả nằm trong một dãy, tức là một hàng của cùng một chữ. *Đoạn đọc qua lỗ mắc cả hai*, và các chỗ lệch của chúng chia đều giữa các dãy và những chỗ khác. Nhưng trong một hệ gene, dãy dài thì hiếm, nên phần các dãy bị đọc sai nói được nhiều hơn số đếm.

::: example ex:f7-11-read-the-run-curve (Lỗ nano đếm nhầm từ đâu?)
Hãy nhìn phần (b). Dãy năm chữ: lỗ cho đúng 11 408 dãy, quá ngắn 106 dãy và quá dài 43 dãy. Phần sai là $149/11557 = 0.0129$, tức là khoảng 1 trong 80.

Dãy mười hai chữ: 29 đúng, 39 quá ngắn và 14 quá dài. Đó là $53/82 = 0.646$, khoảng hai trong ba. Đường cong ngóc lên sau khoảng năm chữ, đúng số chữ vừa với chỗ hẹp (@ex:f7-11-flat-run).
:::

## Các con số có ngày tháng

Những con số này không phải là định luật. Mỗi con số thuộc về một cái máy, một năm, một DNA và một cách đếm.

| | Mọi lỗi | Nguồn |
| --- | --- | --- |
| lỗ nano, đoạn đọc của vi khuẩn | 6 đến 8 phần trăm | nghiên cứu năm 2021 [@delahaye2021] |
| một loại lỗ mới hơn, các vi sinh vật đã biết | khoảng 1 phần trăm ở đoạn đọc thường gặp | nghiên cứu năm 2022 [@sereika2022] |
| lỗ nano và đoạn đọc ngắn, nấm men | 0,35 và 0,13 phần trăm | chúng tôi đếm, đoạn đọc năm 2026 |
| đoạn đọc ngắn, bảy loại máy | 0,09 đến 0,61 phần trăm (tệp đứng giữa của mỗi loại) | 1 943 tệp, nghiên cứu năm 2021 [@stoler2021] |

Từ 2021 đến 2026, các đoạn đọc qua lỗ tốt lên khoảng 20 lần, nếu được phép so những nghiên cứu khác nhau như thế. Ai nói "đoạn đọc dài đầy lỗi" thì nên nói thêm năm.

Số đếm của chính chúng tôi thì quá dễ dãi. Chúng tôi chỉ so được một đoạn đọc ở chỗ nó khớp với hệ gene đã biết. Trong 353 đoạn đọc qua lỗ, 295 đoạn tìm được chỗ, và những đoạn tệ nhất có lẽ nằm trong số còn lại. Và một số "lỗi" có thể là thật: nấm men trong ống đã sống tiếp kể từ khi hệ gene của nó được đọc.

Một nghi can nữa là việc chép thường đi trước cái máy (Chương 9, Nhân bản DNA). Một nghiên cứu đã hỏi điều này với một trình tự đã biết, và bước chép cuối cùng của họ không tạo ra khác biệt nào thấy được [@pfeiffer2018].

## Hãy tự đếm

:::: lab lab:f7-11-two-kinds-of-reads (Hai loại đoạn đọc của một nấm men) {kind=data data=yeast-two-reads minutes=60 alt="Một tờ giấy với một bảng ba hàng hai cột để ghi số lỗi đếm được, một hình vẽ bút chì của một đường cong có một điểm cao, và một hàng chữ với một chữ N trong vòng tròn."}
Bạn cần thư mục `extract` của bộ dữ liệu `yeast-two-reads`, một trình soạn văn bản và một chương trình bảng tính. Một đoạn đọc chiếm bốn dòng: một cái tên, các chữ, một dấu cộng, và với mỗi chữ một kí hiệu cho biết máy chắc đến đâu (Tập F6).

1. *Dự đoán.* Máy nào sẽ cho các đoạn đọc dài hơn, và máy nào nhiều chỗ lệch hơn? Hãy viết ra.
2. *Nhìn chữ N.* Mở `short.fastq` và tìm đoạn đọc có số 12935 trong tên. Tìm chữ N và kí hiệu bên dưới nó. Rồi tìm chữ N trong năm đoạn đọc sau đó, và đếm xem nó đứng thứ mấy trong hàng.
3. *Độ dài.* Lấy độ dài của mười hai đoạn đọc trong `long.fastq` từ bảng `placed.csv`. Giá trị đứng giữa là bao nhiêu? Các đoạn đọc ngắn dài bao nhiêu?
4. *Các vòng.* Trong `rounds.csv`, chia số chữ sai cho số chữ đã so, với các vòng 1, 20, 50, 83, 100 và 149. Vẽ sáu điểm.
5. *Các kiểu.* Trong `errors.csv`, xếp các lỗi của đoạn đọc dài thành ba đống: đổi chữ, lệch trong dãy, lệch khác. Với các lỗi trong dãy, hãy xem độ dài của dãy.
6. *Đối chứng của bạn.* Trong `fields.csv`, cộng vòng 83 lại khi có ô 1208 và khi không có nó. Ở đây trình tự đã biết làm được gì cho bạn?
::::

Một đoạn đọc trong mười hai đoạn sẽ dẫn bạn đi lạc. Đoạn 11 có 35 trong 72 lỗi, và một số lỗi đứng sát nhau. Vì thế bản đồ được vẽ từ cả 353 đoạn.

::: check chk:f7-11-lab-results
Hãy viết ra ba đống, sáu điểm và hai kết quả của vòng 83. Bạn đã nói gì về lỗ nano nếu chỉ nhìn đoạn đọc 11?
:::

::: check chk:f7-11-which-machine
Hai tệp đã mất nhãn. Tệp P có 3 chữ bị đổi và 0 chỗ lệch trong 2 000 chữ. Tệp Q có 1 chữ bị đổi và 5 chỗ lệch trong 2 000 chữ, bốn chỗ nằm trong các hàng chữ A. Mỗi tệp có lẽ đến từ cách đọc nào? Điều gì sẽ làm bạn chắc hơn?
:::
