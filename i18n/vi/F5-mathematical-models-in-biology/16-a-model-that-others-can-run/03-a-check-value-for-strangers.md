---
title: Một giá trị kiểm tra cho người lạ
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/03-a-check-value-for-strangers.md
source_hash: "4b68f2ca"
translator: agent:f5-ch16
reviewed_by: ""
---

Bạn gửi cây hướng dương của mình cho một người bạn. Ba con số và một dòng: $H$ là 254,5, $r$ là 0,0969, cây bắt đầu ở 8,92, và quy tắc là @eq:f5-16-growth-rule. Buổi tối người bạn viết lại: "Cây đẹp đấy! Sau bốn tuần nó cao thêm được mười xentimét." Trong bảng của bạn, lúc ấy nó đã cao 90.

Chuyện gì đã xảy ra? Bạn không ghi đơn vị. Chương trình của người bạn đếm bằng giờ, nên người ấy chia tốc độ cho 24. Nhưng đồng hồ của lần chạy này lại đặt theo ngày. Một con số chưa xong khi các chữ số của nó đã được viết ra.

## Bốn thứ thuộc về một con số

Tập F1 gọi đó là [[provenance-of-a-number|xuất xứ của một con số]]: một con số đáng giá bằng con đường dẫn ngược về nguồn của nó. Với một tham số của mô hình, điều này có nghĩa là bốn thứ.

| Kí hiệu | Giá trị và đơn vị | Nó là gì | Nó từ đâu đến |
| --- | --- | --- | --- |
| $h_0$ | 8,92 cm | chiều cao trung bình tính từ vạch vào ngày 0 | đường cong năm 1919 tại $t = 0$; bản thân các cây có 10 cm |
| $r$ | 0,0969 mỗi ngày | mức lớn lên của một cây nhỏ tính cho mỗi xentimét chiều cao | 2,303 nhân 0,0421 mỗi ngày, hằng số của bài báo |
| $H$ | 254,5 cm | chiều cao trung bình cuối cùng | trung bình của 58 cây vào ngày 84 |

: Các tham số và lúc đầu của cây hướng dương, sẵn sàng để trao lại. {#tbl:f5-16-parameters}

Hãy nhìn cột cuối của dòng đầu. Đường cong không bắt đầu ở nơi cây bắt đầu: vạch mực nằm dưới ngọn 10 xentimét, còn đường cong có 8,92 xentimét lúc đầu. Một người lạ biết bài báo sẽ "sửa" số 8,92 của bạn thành 10, với ý tốt. Nửa câu là đủ để ngăn điều đó. Cũng hãy nói rõ khi một con số là phỏng đoán. "Giả định" là một nguồn trung thực, còn ô trống thì không.

## Một con số mà người lạ có thể chạm trúng

Bây giờ giả sử bạn đã thêm một dòng vào tin nhắn: *vào ngày 28 mô hình cho 90,1 xentimét.* Người bạn sẽ thấy ngay có gì đó sai, trước cả bạn.

::: definition def:f5-16-check-value (Giá trị kiểm tra) {lean="none: this is a definition in words of a part of a hand-over; there is no statement to prove"}
**Giá trị kiểm tra** là một kết quả của mô hình, kèm đơn vị, mà tác giả in ra cùng với đúng quy tắc, các con số và lúc đầu đã cho ra nó. Ai chạy lại mô hình thì so nó với kết quả của chính mình.
:::

Một giá trị kiểm tra chỉ tốn một dòng. Nó cũng làm được nhiều hơn là nói "sai". Vì mỗi lỗi để lại dấu vết riêng, nó thường nói được *cái gì* sai. Trong @tbl:f5-16-faults, có người đã chạy cây hướng dương nhiều lần, mỗi lần mắc một lỗi hay gặp.

| Người lạ đã làm gì | Chiều cao ngày 28, cm | Chiều cao ngày 200, cm |
| --- | --- | --- |
| Mọi thứ đúng như bạn viết | 90,1 | 254,5 |
| Bắt đầu ở 10 cm thay vì 8,92 | 97,1 | 254,5 |
| Lấy $r = 0.0421$, hằng số cho lôgarit thập phân | 26,9 | 253,0 |
| Lấy tốc độ cho một giờ với đồng hồ tính bằng ngày | 9,95 | 19,2 |
| Đi từng bước thẳng dài một tuần | 61,5 | 254,5 |

: Một mô hình, bốn lỗi, hai giá trị kiểm tra có thể chọn. Mỗi dòng có một chỗ thay đổi, còn mọi thứ khác như trong @tbl:f5-16-parameters. {#tbl:f5-16-faults}

Hãy đọc cột cuối trước. Vào ngày 200 cây đúng cao 254,5 xentimét, và gần như mọi cây sai cũng thế. Mỗi đường chữ S kết thúc ở giới hạn của nó, dù dọc đường có chuyện gì. Vậy ngày 200 là một giá trị kiểm tra tồi: nó chỉ cho biết $H$ có đúng không. Ngày 28 là một giá trị tốt. Cây đang ở giữa lúc lớn nhanh, và mỗi lỗi kéo nó đến một chỗ khác.

::: example ex:f5-16-start-rate (Giá trị kiểm tra rẻ nhất)
Ở lúc đầu bạn không cần chạy gì cả, chỉ cần quy tắc và một máy tính bỏ túi:
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = \qty{0.0969}{d^{-1}} \times \qty{8.92}{cm} \times \Bigl( 1 - \frac{8.92}{254.5} \Bigr) = \qty{0.834}{cm/d}. $$
Một cây cao thêm 0,8 xentimét trong ngày đầu là một cây bạn tin được. Ai tìm ra 0,035 thì đã lẫn giờ với ngày. Không độ dài bước nào làm hỏng được con số này, nên hãy đưa nó lên đầu.
:::

Một bộ có ích gồm ba hay bốn giá trị: tốc độ thay đổi ở lúc đầu, một hay hai giá trị ở chỗ đường cong dốc, và một giá trị gần cuối. Hãy cho ít nhất ba chữ số và nói bạn đã tính chúng thế nào. Với cây hướng dương: 0,834 xentimét mỗi ngày ở lúc đầu, rồi 17,00 vào ngày 7, 90,06 vào ngày 28 và 227,01 vào ngày 56.

*Điều nó không làm được.* Giá trị kiểm tra nói rằng hai người đã chạy cùng một mô hình. Nếu bạn mắc lỗi *trước khi* in chúng, một người lạ cẩn thận sẽ trung thành lặp lại lỗi ấy. Reed và Holland đã in mức cao thêm của từng tuần bên cạnh chiều cao, và nhờ thế bắt được lỗi của họ. Vậy hãy tự kiểm tra mình theo hai cách, chẳng hạn một lần bằng công thức đóng và một lần bằng các bước nhỏ.

::: check chk:f5-16-read-the-trace
Ba người lạ chạy cây hướng dương của @tbl:f5-16-parameters. Họ báo 97, 27 và 254 xentimét vào ngày 28. Người cuối viết thêm: "Vào ngày 0 tôi cũng có 254." Mỗi người đã làm gì?
:::

::: check chk:f5-16-empty-cell
Một bài báo về ốc sên cho "tốc độ tăng trưởng 0,2, khối lượng ban đầu 5". Hãy viết ra những câu bạn sẽ hỏi các tác giả.
:::

Dòng cuối của @tbl:f5-16-faults thuộc loại khác. Người lạ này có mọi con số và mọi đơn vị đều đúng, và không gõ nhầm dấu nào. Một bước dài một tuần thì có gì sai?
