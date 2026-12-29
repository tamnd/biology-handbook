---
title: Một ngôn ngữ làm ra cho bảng
source: content/F6-programming-for-biologists/15-reading-r/01-a-language-made-for-tables.md
source_hash: "eb0244df"
translator: agent:f6-ch15
reviewed_by: ""
---

Ba con chim cánh cụt đầu tiên của bảng nặng 3 750 g, 3 800 g và 3 250 g. Mỗi con khác với trung bình của cả ba bao nhiêu? Trên giấy, bạn cộng ba số rồi chia cho 3, được 3 600 g. Sau đó bạn trừ ba lần: 150, 200 và -350.

Trong Go, việc này cần một vòng lặp cho trung bình và một vòng lặp thứ hai cho phép trừ. Dưới đây là trọn một chương trình R, trong tệp `masses.R`, và bên dưới là lần chạy:

```r file=examples/F6/c15vector/masses.R.txt region=masses
# Body masses in g of the first three penguins of the table.
masses <- c(3750, 3800, 3250)
mean(masses)
masses[1]
masses - mean(masses)
```

```text file=examples/F6/c15vector/session.txt region=masses
$ Rscript masses.R
[1] 3600
[1] 3750
[1]  150  200 -350
```

Hãy đọc nó từng dòng.

- Dấu `#` mở đầu một chú thích, như `//` trong Go.
- `c(3750, 3800, 3250)` xếp ba giá trị thành một hàng. R gọi một hàng như thế là *vectơ*, và `c` là viết tắt của "combine", nghĩa là gộp lại. Mũi tên `<-` đặt hàng ấy vào chiếc hộp có tên `masses`. Hãy đọc nó là "nhận": masses nhận ba giá trị này [@rintro2026].
- `mean(masses)` là lời gọi một hàm có sẵn trong R. Không ai phải viết nó, và cũng không có dòng nào ra lệnh in: một giá trị đứng một mình trên một dòng thì được in ra.
- `masses[1]` hỏi một vị trí của hàng.
- `masses - mean(masses)` lấy cả một hàng trừ đi một số, và ba đáp án đi ra.

Không có `package`, không có `main`, và bạn không thấy trình biên dịch nào. Lệnh `Rscript` đọc tệp từ trên xuống và làm hết dòng này đến dòng khác. Dấu `[1]` ở bên trái mỗi dòng kết quả là để giúp mắt. Nó nói rằng dòng ấy bắt đầu từ vị trí 1 của câu trả lời.

## Cả một hàng cùng lúc

Dòng cuối của chương trình là trái tim của R. Một dấu như `-` hay `*` tác động lên từng vị trí của một hàng, và vòng lặp nằm ẩn bên trong. @fig:f6-15-boxes vẽ điều đó. Đây là một [[array-operation|phép toán trên cả mảng]], và Chương 14, Đọc Python, cũng gặp ý tưởng này.

::: figure fig:f6-15-boxes {fig=f6-15-boxes width=1 alt="Phía trên, ba khối lượng 3750, 3800 và 3250 xuất hiện hai lần trong một hàng ba chiếc hộp. Bên trái, dưới chữ Go, các vị trí là 0, 1 và 2. Bên phải, dưới chữ R, chúng là 1, 2 và 3. Phía dưới, hàng 3750, 3800, 3250 trừ đi một hộp chứa 3600 cho ra một hàng ba hộp chứa 150, 200 và âm 350. Chiếc hộp 3600 được vẽ lại, nhạt màu, dưới mỗi khối lượng."}
Phía trên: một hàng khối lượng, và số thứ tự các vị trí của nó trong hai ngôn ngữ. Phía dưới: số trung bình được dùng lại cho từng vị trí của hàng.
:::

## R đếm từ 1

Hãy nhìn nửa trên của hình. Con chim đầu tiên là `masses[0]` trong Go và `masses[1]` trong R. Không bên nào sai. Vị trí trong Go nói bạn đi bao nhiêu bước kể từ chỗ bắt đầu, còn vị trí trong R nói đó là thứ mấy.

Chuyện gì xảy ra khi bạn quên mình đang ở trong ngôn ngữ nào? Chương trình này hỏi vị trí 0, và nó còn có một con chim mà không ai cân:

```r file=examples/F6/c15vector/hole.R.txt region=hole
masses <- c(3750, 3800, 3250, NA)
mean(masses)
mean(masses, na.rm = TRUE)
masses[0]
```

```text file=examples/F6/c15vector/session.txt region=hole
$ Rscript hole.R
[1] NA
[1] 3600
numeric(0)
```

Dòng cuối của kết quả, `numeric(0)`, là một hàng số không có gì bên trong. Không có lỗi nào, và tập lệnh chạy tiếp. Trong R, một hàng rỗng có thể đi qua thêm mười dòng nữa rồi một kết quả lạ mới lộ ra. Khi bạn thấy `numeric(0)`, hãy quay lại và tìm một vị trí không tồn tại.

## Lỗ hổng vẫn là lỗ hổng

Giờ đến dòng đầu của kết quả. Trung bình của bốn con chim, trong đó một con là NA, là NA. R có một dấu dành cho [[missing-value|giá trị khuyết]] ngay trong ngôn ngữ, và nó theo một quy tắc giản dị: một tổng có chứa một số chưa biết thì cũng chưa biết [@rintro2026].

Như thế là trung thực, và nó trả lời câu hỏi thứ nhất ở trang mở đầu. Nếu bạn muốn trung bình của những con chim đã được cân, bạn phải nói ra. Cụm `na.rm = TRUE` nghĩa là "bỏ các NA: có".

Vậy `na.rm = TRUE` trong tập lệnh của người khác là một quyết định, và bạn có thể hỏi về nó. Bao nhiêu con chim đã bị bỏ ra? Vì sao chúng không có khối lượng? Công cụ của các ngôn ngữ khác quyết định theo cách khác. Hàm `mean` của công cụ pandas trong Python bỏ qua các lỗ hổng khi bạn không nói gì [@pandasmean2026]. Với 344 hàng của bảng chim cánh cụt, nó cho 4 201,8 g, còn trung bình của chính cột ấy trong R là NA.

::: check chk:f6-15-heavier-bird
Trong `masses.R`, bạn đổi 3250 thành 4250. Hãy viết ra ba dòng của kết quả trước khi xem đáp án.
:::
