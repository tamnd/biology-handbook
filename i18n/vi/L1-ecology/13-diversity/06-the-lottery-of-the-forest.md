---
title: Cuộc xổ số của khu rừng
source: content/L1-ecology/13-diversity/06-the-lottery-of-the-forest.md
source_hash: "027bf853"
translator: agent:l1-ch13
reviewed_by: ""
---

Ban đêm một cơn bão quật ngã một cây già. Đến sáng trong rừng có một lỗ hổng, với chừng một chục cây mầm ở rìa. Năm mươi năm nữa một trong số chúng sẽ đứng ở đó. Cây nào? Cho đến đây chúng ta đi tìm lí do. Bây giờ hãy giả sử không có lí do nào. Hãy giả sử mọi cây của mọi loài đều bằng nhau: cùng khả năng chết, cùng khả năng để lại một cây con trong lỗ hổng. Nhiều loài như thế sẽ tồn tại được bao lâu?

## Chơi bằng tay

Hãy viết các số từ 0 đến 9 thành một hàng. Cây 0 đến cây 4 thuộc loài A, và cây 5 đến cây 9 thuộc loài B. Bây giờ hãy bốc thăm hai chữ số. Chữ số thứ nhất là cây chết. Chữ số thứ hai là cây mẹ có cây mầm chiếm chỗ ấy. Nếu hai chữ số giống nhau, hãy bốc lại. Hãy điền tiếp những chỗ trống.

| Bốc được | Chết | Cây mẹ | Số cây A | Số cây B |
| --- | --- | --- | --- | --- |
| lúc đầu | | | 5 | 5 |
| 3, 7 | A | B | 4 | 6 |
| 0, 5 | A | B | 3 | 7 |
| 8, 2 | B | A | ? | ? |
| 6, 1 | B | A | ? | ? |
| 4, 9 | A | B | ? | ? |

Các dòng tiếp theo là 4 và 6, 5 và 5, rồi 4 và 6. Không gì đẩy A lên hay kéo B xuống. Các con số đi lang thang. Nhưng có một chỗ mà từ đó chúng không quay lại. Khi cây A cuối cùng chết, không cây mầm nào của A còn có thể đứng ở đây nữa. Vậy khi chỉ có may rủi, khu rừng mất dần từng loài cho đến khi còn lại một loài.

Tập E1 đã kể cùng câu chuyện này với các bản sao của một gene thay cho cây. Ở đó nó tên là [[genetic-drift>|phiêu bạt di truyền]].

## Hai khu rừng, một quy tắc

Mười cây thì xong nhanh. Chúng tôi cho máy tính chơi với 500 cây, mỗi loài trong mười loài có 50 cây, và mỗi năm năm cây chết. Đó là một cây trên một trăm, nên trung bình một cây sống 100 năm. @fig:l1-13-lottery-runs cho thấy hai lần chạy của cùng một chương trình.

::: figure fig:l1-13-lottery-runs {fig=l1-13-lottery-runs width=1 alt="Hai đồ thị cạnh nhau, khu rừng 1 và khu rừng 2. Cạnh dưới là số năm từ 0 đến 20 000, chiều đứng là số cây của một loài từ 0 đến 400. Mười đường cùng bắt đầu ở 50 cây rồi lang thang lên xuống. Ở cả hai khu rừng, bảy đường chạm số không và ba đường còn lại. Ở khu rừng 1, loài A kết thúc cao nhất với 302 cây, còn B mất đi vào khoảng năm 16 000. Ở khu rừng 2, loài B kết thúc cao nhất với 325 cây, còn A có 100 cây."}
Hai lần chạy của một cuộc xổ số với các loài bằng nhau. Mỗi đường là một loài, và A và B là cùng hai loài ấy trong cả hai lần chạy. Các con số đến từ chương trình ngắn của chính chúng tôi, không phải từ một khu rừng.
:::

Một người chỉ thấy khu rừng 1 sẽ nói A là loài cây tốt hơn. Không phải vậy. Sau 20 000 năm, trong mỗi lần chạy, bảy trong mười loài đã mất và ba loài còn lại.

Việc này diễn ra nhanh đến đâu? Hãy lấy ngẫu nhiên hai cây và hỏi chúng có khác loài không. Với mười loài có số cây bằng nhau, chúng khác loài với xác suất 0,90. Mỗi cái chết làm xác suất này giảm đi một chút, tính trung bình theo hệ số

$$ 1 - \frac{2}{N(N-1)} $$ {#eq:l1-13-lottery}

trong đó $N$ là số cây. Trong đó không có gì khác, ngay cả số loài cũng không.

::: example ex:l1-13-half-life (Bao lâu thì mất một nửa sự khác nhau?)
Với $N = 500$, hệ số là $1 - 2/(500 \times 499) = 0.999992$. Để xác suất ấy giảm một nửa cần $0.693 \times 500 \times 499 / 2 = 86452$ cái chết. Với 5 cái chết mỗi năm, đó là khoảng 17 000 năm. Nếu một cây sống 100 năm thì đó là khoảng 170 đời cây.

Một trường hợp giới hạn để kiểm tra: với $N = 2$, hệ số là $1 - 2/(2 \times 1) = 0$. Một cây chết, và con của cây kia chiếm chỗ nó. Khi đó cả hai cùng một loài, và sự khác nhau mất hẳn sau một cái chết. Quy tắc nói đúng như vậy.
:::

Một dạng tiện dùng của quy tắc: thời gian giảm một nửa bằng khoảng $0.35\,N$ đời cây. Một khu rừng lớn mất các loài của nó rất chậm. Với 21 457 cây của ô rừng ở Panama, sẽ cần khoảng 7 400 đời cây, tức 740 000 năm. May rủi phá huỷ độ giàu loài, nhưng trong một khu rừng lớn nó làm việc ấy chậm. Một khu rừng có thể giữ nhiều loài rất lâu mà không cần lí do nào giữ chúng lại.

Và cánh cửa kia vẫn mở. Nếu vài loài mới từ bên ngoài vào hoặc tách ra, chúng bù cho vài loài mà may rủi lấy đi. Stephen Hubbell đã xây cả một lí thuyết trên điều này, trước hết cho một khu rừng khô ở Costa Rica [@hubbell1979], rồi cho mọi quần xã gồm những loài giống nhau [@hubbell2001]. Tên của nó là [[neutral-theory-of-biodiversity>|thuyết trung tính về đa dạng sinh học]].

::: simulation sim:l1-13-lottery (Một khu rừng rút thăm) {sim=lottery}
Chương trình `lottery` theo một khu rừng có 500 cây thuộc 10 loài, mỗi loài 50 cây. Mọi con số đều tự đặt ra. Mỗi năm có 5 cây chết, và cây nào cũng có thể là cây ấy. Một cây con mọc ngay vào chỗ trống, và cây mẹ của nó là một cây khác trong rừng, chọn bằng rút thăm. Không loài nào hơn loài nào. Chương trình cho 4 000 khu rừng như thế chạy 10 000 năm và ghi vào `sims/L1/lottery/out/`. Trung bình loài 1 vẫn có 51,3 cây, sai số chuẩn 1,4, nên trung bình của nó không rời khỏi 50. Nhưng trong từng khu rừng, các loài mất dần. Lúc cuối, trung bình còn 4,25 loài, và loài đông nhất có 257 cây. Hai cây chọn ngẫu nhiên khác loài với xác suất 0,606, còn lúc đầu là 0,902. Giá trị đúng là 0,604.

*Điều nó bỏ qua.* Các loài thật khác nhau về ánh sáng, nước, đất và kẻ thù, và điều đó có thể giữ cho một loài hiếm khỏi mất đi. Phần lớn hạt thật rơi gần cây mẹ. Chương trình không nói rằng một khu rừng thật vận hành bằng rút thăm. Nó cho thấy may rủi làm được gì khi không có gì khác tác động.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./L1/lottery -trees 100`. Ở khu rừng nhỏ này, sau cùng thời gian ấy, trung bình chỉ còn 1,37 loài. Sau đó hãy chạy với `-outside 0.01`, để cứ 100 hạt thì có một hạt đến từ ngoài rừng. Trước hết hãy nói một ít hạt như vậy có giữ được phần lớn trong 10 loài không.
:::

## Hai cánh cửa, đếm được

Ở Barro Colorado người ta đã đếm hai cánh cửa ấy trong 28 năm. Bảng này tính mọi thân cây từ 1 cm trở lên [@condit2012].

| Giữa hai lần điều tra | Số loài lúc đầu | Đến | Mất |
| --- | --- | --- | --- |
| 1982 và 1985 | 296 | 2 | 1 |
| 1985 và 1990 | 297 | 4 | 7 |
| 1990 và 1995 | 294 | 4 | 5 |
| 1995 và 2000 | 293 | 4 | 6 |
| 2000 và 2005 | 291 | 5 | 5 |
| 2005 và 2010 | 291 | 3 | 6 |

Hãy cộng các cột: 22 lần một loài đến, và 30 lần một loài mất. Danh sách đi từ 296 xuống 288. Cũng trong những năm ấy có 170 933 cây non vào sổ điều tra, nên cứ khoảng 7 800 cây thì một cây là cây đầu tiên của một loài mới với ô rừng. Các tác giả hỏi một cuộc xổ số thuần tuý cần bao nhiêu loài mới đến để giữ được độ giàu loài của khu rừng này. Số cần và số đếm được rất gần nhau.

## Cuộc xổ số dùng để làm gì

Điều này có nghĩa khu rừng là một cuộc xổ số không? Không. Mô hình khớp với một con số, đó là độ giàu loài. Nó còn phải đứng vững trước những con số khác, và ở đó nó gặp khó.

- Các rạn san hô ở Ấn Độ Dương và Thái Bình Dương khác nhau theo những cách mà mô hình trung tính không cho ra [@dornelas2006].
- May rủi thì chậm. Robert Ricklefs lập luận rằng chỉ riêng sự trôi dạt không thể giải thích các khu rừng thay đổi nhanh như thế nào [@ricklefs2006].
- Các láng giềng ở Ecuador khác nhau nhiều hơn mức mô hình cho phép (@sec:many-places-in-one-forest), và láng giềng cùng loài thì gây hại (@sec:enemies-near-the-mother-tree). Vậy cây của các loài khác nhau không bằng nhau.

Cuộc xổ số có một công dụng khác. Nó cho bạn biết nên chờ đợi gì khi không có gì đặc biệt xảy ra. Một loài tăng suốt ba mươi năm, hay một danh sách mất tám loài, chỉ cần một lời giải thích nếu cuộc xổ số không dễ làm được điều tương tự. Đó là công việc của một [[null-distribution|phân bố không]], ở đây được dựng từ những cái cây chết đi.

::: check chk:l1-13-lottery-winner
Ở khu rừng 2 trong @fig:l1-13-lottery-runs, loài B có 325 trong 500 cây. Một người bạn nói: "B chắc hẳn là loài cạnh tranh giỏi nhất." Bạn trả lời thế nào, và bạn sẽ làm gì để cho người ấy thấy?
:::

::: check chk:l1-13-small-and-large
Hai hòn đảo bắt đầu với cùng những loài như nhau. Một đảo có 1 000 cây, đảo kia có 100 000 cây. Không có hạt nào từ bên ngoài đến. Đảo nào mất các loài của nó nhanh hơn, và nhanh hơn bao nhiêu lần?
:::
