---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/summary.md
source_hash: "650ce4bb"
translator: agent:f5-ch16
reviewed_by: ""
---

@fig:f5-16-summary đặt cả chương lên một trang.

::: figure fig:f5-16-summary {fig=f5-16-summary width=1 alt="Bên trái, một tác giả ngồi ở bàn có một cây hướng dương nhỏ. Ở giữa là một gói có bảy dòng: câu hỏi và hình vẽ; quy tắc; biến trạng thái, lúc đầu; tham số, đơn vị; cách tính và bước; giá trị kiểm tra; giấy phép, phiên bản. Bên phải, một người lạ ngồi ở bàn có máy tính cho thấy một đường cong chữ S. Một mũi tên dẫn từ tác giả qua gói đến người lạ, và một mũi tên thứ hai tên là câu hỏi dẫn ngược lại."}
Những gì đi từ tác giả đến người lạ. Nếu một dòng của gói để trống, người lạ phải đoán.
:::

Trong 455 mô hình đã công bố, 233 chạy đúng như đã in và 169 không chạy chút nào, thường nhất là vì thiếu một con số (@ev:f5-16-455-models). Chạy lại một mô hình nghĩa là cùng quy tắc và con số cho cùng bức tranh. Mô hình vẫn có thể sai (@sec:half-of-the-models-would-not-run).

Một đường cong năm 1919 hiện ra lại chính xác đến 0,13 xentimét, vì bài báo in một phương trình, ba hằng số có đơn vị và mười hai chiều cao (@tbl:f5-16-rebuild). Bước cuối trong năm bước tìm điểm đầu tiên mà hai đường cong tách nhau (@mech:f5-16-rebuild). Một hằng số cho lôgarit thập phân phải được nhân với 2,303 trước khi đi vào một tốc độ thay đổi (@eq:f5-16-natural-rate).

Một con số sẵn sàng lên đường khi nó có giá trị, đơn vị, ý nghĩa và nguồn. Một giá trị kiểm tra giúp người lạ tìm ra lỗi mà không cần bạn (@def:f5-16-check-value). Hãy chọn nó ở chỗ đường cong dốc, không phải ở chỗ mọi phiên bản gặp nhau (@tbl:f5-16-faults).

Cùng một quy tắc có thể cho những con số khác nhau trên hai cái máy. Bước có thể quá dài, một tốc độ có thể là $0/0$ tại một điểm, hay các tệp có thể đến theo thứ tự khác (@ev:f5-16-four-computers). Hãy lấy nửa bước và xem kết quả có xê dịch không (@sec:the-same-rule-on-another-machine).

SBML là một ngôn ngữ cho các tệp mô hình, không thuộc về chương trình nào, và một kho lưu trữ mô hình như BioModels giữ chúng dưới những cái tên lâu bền (@def:f5-16-model-archive). Tệp ngăn được lỗi gõ, nhưng không ngăn được con số sai (@sec:a-model-that-a-machine-can-read).

Không có giấy phép thì không ai được sửa mô hình của bạn hay chuyển nó đi. Một giấy phép mở đồng ý từ trước (@def:f5-16-open-licence), và một số phiên bản nói trạng thái nào đã được dùng (@sec:who-may-use-the-model).

Cây hướng dương kể được thành hai câu chuyện, một với kích thước làm phanh và một với đồng hồ, và cả hai cho cùng một đường cong (@eq:f5-16-same-brake). Một quãng ngừng lớn sẽ phân biệt chúng. Tờ bàn giao có bảy dòng (@tbl:f5-16-sheet), và dòng khó nhất tuỳ vào thứ bạn mô hình hoá (@sec:a-hand-over-across-scales).

## Thuật ngữ mới

| Thuật ngữ | Phần |
| --- | --- |
| giá trị kiểm tra | @sec:a-check-value-for-strangers |
| kho lưu trữ mô hình | @sec:a-model-that-a-machine-can-read |
| giấy phép mở | @sec:who-may-use-the-model |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $h$ | chiều cao trung bình của các cây tính từ vạch mực | cm | @sec:rebuild-a-sunflower-of-1919 |
| $H$ | chiều cao trung bình cuối cùng của đường cong | cm | @sec:rebuild-a-sunflower-of-1919 |
| $t$ | thời gian từ khi các cây được đánh dấu | ngày | @sec:rebuild-a-sunflower-of-1919 |
| $t_{1/2}$ | ngày cây đạt một nửa chiều cao cuối cùng | ngày | @sec:rebuild-a-sunflower-of-1919 |
| $K$ | hằng số của bài báo, cho lôgarit thập phân | 1/ngày | @sec:rebuild-a-sunflower-of-1919 |
| $r$ | mức lớn lên của một cây nhỏ tính cho mỗi xentimét chiều cao | 1/ngày | @sec:rebuild-a-sunflower-of-1919 |

## Nhớ lại

Gấp sách lại và trả lời trên giấy. Ba câu hỏi cuối quay lại các phần trước của bộ sách.

::: check chk:f5-16-recall
1. Trong 455 mô hình, bao nhiêu mô hình chạy đúng như đã in, và bao nhiêu không chạy chút nào?
2. Hãy nêu ba lí do được tìm thấy nhiều nhất.
3. Chạy lại một mô hình có nghĩa là gì, và không có nghĩa là gì?
4. Bạn tính tốc độ $r$ từ một hằng số $K$ cho lôgarit thập phân thế nào, và vì sao?
5. Vì sao một giá trị ở cuối đường chữ S là một giá trị kiểm tra tồi?
6. Khi không có công thức đóng, làm sao bạn biết một bước quá dài?
7. Hãy đọc thuộc bảy dòng của tờ bàn giao.
8. Chương 10, Dịch bệnh: vì sao một trận dịch kết thúc trước khi mọi người đều đã mắc bệnh?
9. Chương 4, Giới hạn của tăng trưởng: hai thừa số trong $rN(1 - N/K)$ nói gì bằng lời?
10. Tập F1, Những chữ số trung thực: một cây thước chia đến milimét, và máy tính biến chiếc lá của bạn thành 4,2173 cm. Bạn viết bao nhiêu chữ số?
:::
