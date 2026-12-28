---
title: Chấm trước, trung bình sau
source: content/L5-field-biology/14-asking-a-question/04-dots-before-means.md
source_hash: "61587687"
translator: agent:l5-ch14
reviewed_by: ""
---

Tối 17 tháng 5, cuốn sổ tay nằm trên bàn bếp, dày thêm 32 trang. "Thế nào?" em trai của Mai hỏi. "Bên nào thắng?"

Chưa ai biết. Trước hết các trang được chép vào một bảng, mỗi lượt xem một đoạn là một hàng. Đây là sáu trong 32 hàng, có đủ mọi rắc rối của nghiên cứu. Các cột giờ bắt đầu, người quan sát và độ chắc được bỏ đi. Mọi con số là tự đặt.

| Trang | Ngày | Cặp | Đoạn | Đợt | Số loại | Ghi chú |
| --- | --- | --- | --- | --- | --- | --- |
| 13 | 2026-05-09 | 5 | rào cây | 1 | 6 | |
| 14 | 2026-05-09 | 5 | rào lưới | 1 | 3 | |
| 27 | 2026-05-16 | 5 | rào cây | 2 | 5 | |
| 28 | 2026-05-16 | 5 | rào lưới | 2 | NA | một xe tải đỗ chắn phía trước |
| 35 | 2026-05-17 | 8 | rào lưới | 2 | 0 | mười phút, không thấy gì |
| 38 | 2026-05-17 | 6 | rào cây | 2 | 1 | bị chặt trơ gốc hôm trước |

Số không và NA trông như láng giềng, mà chúng trái ngược nhau. Số không nói: chúng tôi đã nhìn mười phút, và không có gì. NA nói: chúng tôi đã không nhìn. Số không được tính vào trung bình, còn NA thì không.

## Tám cặp

Quy tắc 6 của kế hoạch bây giờ quyết định hai trường hợp. Với cặp 5, đợt thứ hai không có hàng rào lưới, nên chỉ đợt đầu được tính. Với cặp 6, một người lạ đã chặt hàng rào cây trước đợt thứ hai. Năm mét gốc cây không phải là hàng rào của câu hỏi, nên ở đó cũng chỉ đợt đầu được tính.

Bảng sau có mọi lượt. Những số đếm trong ngoặc không được dùng, theo quy tắc 6. Hiệu là hàng rào cây trừ hàng rào lưới.

| Cặp | Rào cây, đợt 1 và 2 | Rào lưới, đợt 1 và 2 | Rào cây, trung bình | Rào lưới, trung bình | Hiệu |
| --- | --- | --- | --- | --- | --- |
| 1 | 7; 6 | 3; 3 | 6,5 | 3 | 3,5 |
| 2 | 5; 6 | 3; 3 | 5,5 | 3 | 2,5 |
| 3 | 9; 8 | 4; 3 | 8,5 | 3,5 | 5 |
| 4 | 3; 4 | 3; 2 | 3,5 | 2,5 | 1 |
| 5 | 6; (5) | 3; NA | 6 | 3 | 3 |
| 6 | 6; (1) | 2; (2) | 6 | 2 | 4 |
| 7 | 2; 3 | 4; 5 | 2,5 | 4,5 | -2 |
| 8 | 2; 1 | 2; 0 | 1,5 | 1 | 0,5 |

## Nhìn trước khi tính

Hãy vẽ mọi cặp trước khi tính bất cứ thứ gì khác. Trong @fig:l5-14-paired-dots, mỗi đường nối hàng rào cây với hàng rào lưới của một cặp.

::: figure fig:l5-14-paired-dots {fig=l5-14-paired-dots width=0.8 alt="Số loại trong mười phút, từ 0 đến 10, của hàng rào cây ở bên trái và hàng rào lưới ở bên phải. Tám đường nối hai đoạn của mỗi cặp. Bảy đường đi xuống từ hàng rào cây sang hàng rào lưới, từ 8,5 xuống 3,5, 6,5 xuống 3, 6 xuống 3, 6 xuống 2, 5,5 xuống 3, 3,5 xuống 2,5 và 1,5 xuống 1. Một đường, ghi nhãn cặp 7, đi lên từ 2,5 đến 4,5."}
Tám cặp, một ví dụ với số liệu tự đặt. Một đường đi xuống về bên phải là một cặp mà hàng rào cây có nhiều loại hơn.
:::

Bạn thấy gì? Bảy đường đi xuống và một đường đi lên. Các hàng rào cây tản rộng, từ 1,5 đến 8,5 loại, còn các hàng rào lưới tản ít hơn. Cặp 7 đi ngược lại số còn lại. An tìm trang của nó và thấy ghi chú "dây leo đang nở hoa phủ kín lưới". Theo quy tắc của @sec:from-i-wonder-to-a-count nó là một hàng rào lưới, nên nó ở lại. Một hình vẽ cũng bắt được những lỗi viết nhầm: một số 65 thay cho 6,5 sẽ nhảy ra khỏi tờ giấy.

Đến lúc này mới tới trung bình.

::: example ex:l5-14-mean-difference (Trung bình của tám hiệu)
*Cộng các hiệu.* $3.5 + 2.5 + 5 + 1 + 3 + 4 - 2 + 0.5 = 17.5$

*Chia cho số cặp.* $17.5 / 8 = 2.1875$, khoảng 2,2 loại.

*Kiểm tra bằng cách khác.* Các hàng rào cây có trung bình $(6.5 + 5.5 + 8.5 + 3.5 + 6 + 6 + 2.5 + 1.5) / 8 = 5$ loại và các hàng rào lưới $(3 + 3 + 3.5 + 2.5 + 3 + 2 + 4.5 + 1) / 8 = 2.8125$. Hiệu vẫn như vậy.
:::

## Một đồ thị gây hiểu lầm

Em trai của Mai làm một tấm áp phích: hai cột, cột này cao vượt cột kia. @fig:l5-14-two-axes cho thấy hai cột của em và một bản trung thực.

::: figure fig:l5-14-two-axes {fig=l5-14-two-axes width=1 alt="Hai đồ thị cột của cùng hai trung bình, 5 loại cho hàng rào cây và 2,8 cho hàng rào lưới. Hình a: trục bắt đầu ở 2,5, và cột của hàng rào cây cao gấp tám lần cột của hàng rào lưới. Hình b: trục bắt đầu ở 0, cột của hàng rào cây cao chưa đến hai lần, và tám chấm trên mỗi cột cho thấy từng đoạn."}
Cùng hai trung bình ấy, vẽ hai lần. Ở (a) trục bắt đầu từ 2,5. Ở (b) trục bắt đầu từ 0, và mỗi chấm là một đoạn.
:::

::: example ex:l5-14-eight-times (Các cột trông cao bao nhiêu?)
*Từ số không.* Cột hàng rào cây cao gấp $5 / 2.8125 = 1.8$ lần cột hàng rào lưới.

*Từ 2,5.* Hai cột cao $5 - 2.5 = 2.5$ và $2.8125 - 2.5 = 0.3125$, và $2.5 / 0.3125 = 8$.
:::

Mắt so sánh các độ dài, và một cột bắt đầu ở 2,5 có độ dài sai. Mánh này có đánh lừa được cả người đã biết nó không?

::: evidence ev:l5-14-cut-axis (Trục bị cắt đánh lừa cả người đã được báo trước)
*Câu hỏi.* Một đồ thị cột có trục bị cắt có làm cho một sự khác nhau trông lớn hơn không, ngay cả với người xem đã biết mánh ấy?

*Phương pháp.* Brenda Yang và các cộng sự cho xem các đồ thị cột trong năm nghiên cứu và hỏi sự khác nhau lớn bao nhiêu.

*Đối chứng.* Đồ thị có trục bị cắt được đặt bên đồ thị có trục bắt đầu ở số không.

*Kết quả.* Trong tất cả người tham gia, 83,5 phần trăm thấy sự khác nhau lớn hơn khi trục bị cắt. Tác động vẫn còn sau khi người xem đã được dạy về nó, và nghiên cứu sinh tiến sĩ cũng mắc phải [@yang2021].

*Loại trừ.* Rằng một lời báo trước trong chú thích là đủ.

*Còn bỏ ngỏ.* Chúng tôi chỉ đọc bản tóm tắt, nên không nói được độ lớn của tác động thay đổi thế nào theo đồ thị.
:::

Vậy hãy để cột bắt đầu từ số không. Đồ thị chấm thì không bắt buộc, vì nó cho thấy vị trí, nhưng trục của nó phải dễ đọc. Và hãy cho xem từng đoạn. Cột không có chấm thì giấu mất cặp 7.

::: check chk:l5-14-forgotten-zero
Em trai của Mai gõ lại bảng và bỏ số không của cặp 8, "vì ở đó có gì đâu". Hiệu của cặp 8 thành bao nhiêu?
:::

## Mười phút

Hãy tìm một đồ thị cột trên báo, trên bao bì thực phẩm hay trên điện thoại, và xem trục của nó bắt đầu ở đâu. Vẽ lại nó từ số không trên giấy kẻ ô. Nếu nó đã bắt đầu từ số không, hãy vẽ bản gây hiểu lầm. Dưới mỗi hình hãy ghi cột này cao gấp mấy lần cột kia.

Bảy đường đi xuống. Có thể nào đó là may không?
