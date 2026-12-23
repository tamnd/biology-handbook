---
title: Tóm tắt
source: content/G1-genetics/09-three-genes-at-once/summary.md
source_hash: 1e910501
translator: agent:g1-c1-09
reviewed_by: ""
---

::: figure fig:g1-09-summary {fig=g1-09-summary width=0.95 alt="Hai khung. Khung bên trái, tiêu đề một khoảng cách từ hai gene và đánh dấu bằng một dấu chéo, cho thấy một đường thẳng với hai gene cách xa và một chú thích rằng phần tái tổ hợp dừng ở một nửa và bỏ sót các trao đổi chéo kép. Khung bên phải, tiêu đề ba gene cùng một lúc và đánh dấu bằng một dấu tích, cho thấy bốn kết quả: một đường thẳng với a, c, b cho thứ tự; 10 cộng 20 đơn vị bản đồ cho hai khoảng cách cộng lại; c bằng 0.6 cho sự trùng hợp; và một đường cong nhỏ đi lên cho hàm bản đồ. Một dòng bên dưới ghi các khoảng ngắn cộng lại; một hàm bản đồ hiệu chỉnh một khoảng dài."}
:::

Hai gene cho một khoảng cách nhưng không cho thứ tự, vì một đường thẳng với hai điểm không có điểm giữa (@sec:the-trouble-with-two-points). Một [phép lai ba điểm]{.idx} theo dõi ba gene liên kết qua một phép lai: một bố mẹ dị hợp ba lai với một thể kiểm lặn ba lần, sao cho mỗi đời con thể hiện ba allele nó nhận từ thể dị hợp ba (@def:three-point-cross). Đời con rơi vào tám lớp, mỗi lớp ứng với một loại giao tử, và tám phép đếm ấy mang thứ tự, hai khoảng cách và sự nhiễu.

Đọc tám lớp từ hai đầu. Hai lớp phổ biến nhất là các lớp bố mẹ; hai lớp hiếm nhất là các [trao đổi chéo kép]{.idx}, vốn cần một trao đổi chéo ở cả hai khoảng cùng một lúc (@def:double-crossover). Cặp hiếm nhất gọi tên gene giữa: một trao đổi chéo kép đổi chỗ gene giữa và để hai gene ngoài ở nguyên chỗ, nên gene nào khác nhau giữa một lớp trao đổi chéo kép và một lớp bố mẹ thì gene đó nằm ở giữa (@sec:eight-classes-and-the-order). Trong phép lai đã làm thứ tự ra là $a$, $c$, $b$.

Mỗi khoảng có một khoảng cách bản đồ, đọc là phần tái tổ hợp ngang qua nó, với các trao đổi chéo kép được tính vào cả hai khoảng vì chúng tái tổ hợp ở cả hai (@sec:the-two-map-distances). Phép lai đã làm cho 10 đơn vị bản đồ cho khoảng thứ nhất và 20 cho khoảng thứ hai, nên $a$ và $b$ cách nhau 30. Một phép đếm hai gene trực tiếp của $a$ và $b$ cho ít hơn, 27.6, vì các trao đổi chéo kép đưa các gene ngoài trở lại cách ghép đôi bố mẹ và vì thế giấu khỏi phép đếm.

Các trao đổi chéo không độc lập: một trao đổi chéo làm giảm cơ hội của một cái khác ở gần đó, đó là [sự nhiễu]{.idx} (@def:interference). Bạn đo nó bằng [hệ số trùng hợp]{.idx} $c$, số trao đổi chéo kép quan sát trên số chờ đợi dưới độc lập, và sự nhiễu là $1 - c$ (@def:coefficient-of-coincidence). Phép lai đã làm có $0.10 \times 0.20 \times 1000 = 20$ chờ đợi và 12 quan sát, nên $c = 0.6$ và sự nhiễu là 0.4 (@sec:interference-and-coincidence).

Trên một đoạn dài tần số tái tổ hợp tụt sau khoảng cách thật và không bao giờ vượt quá một nửa, vì một thể tái tổ hợp cần một số lẻ trao đổi chéo và số lẻ cùng số chẵn cân bằng ra. Một [hàm bản đồ]{.idx} hiệu chỉnh cho các trao đổi chéo bội bị giấu, biến một tần số thành một khoảng cách (@def:map-function). [Hàm Haldane]{.idx} giả thiết không có nhiễu (@mod:haldane-function); [hàm Kosambi]{.idx} cho phép nhiễu và khớp dữ liệu thật tốt hơn trên các khoảng cách ngắn và trung bình (@mod:kosambi-function). Đưa tần số ngoài 0.276 qua chúng: Haldane cho 40 đơn vị bản đồ, quá xa, và Kosambi cho 31, gần với 30 mà bản đồ khoảng cho (@sec:map-functions).

Xuyên suốt tất cả chạy một quy tắc: một khoảng cách bản đồ đếm các trao đổi chéo. Thứ tự, hai khoảng cách, sự nhiễu và phép hiệu chỉnh của hàm bản đồ đều là những cách đọc tần suất, và cách thức, các trao đổi chéo đã rơi giữa các gene.

## Thuật ngữ mới

| Thuật ngữ | Phần |
| --- | --- |
| phép lai ba điểm | @sec:the-trouble-with-two-points |
| trao đổi chéo kép | @sec:eight-classes-and-the-order |
| sự nhiễu | @sec:interference-and-coincidence |
| hệ số trùng hợp | @sec:interference-and-coincidence |
| hàm bản đồ | @sec:map-functions |
| hàm Haldane | @sec:map-functions |
| hàm Kosambi | @sec:map-functions |

## Nhắc lại

::: check chk:g1-09-recall
1. Vì sao hai gene cho một khoảng cách nhưng không cho một thứ tự? Một gene thứ ba thêm gì?
2. Phép lai ba điểm là gì? Vì sao bố mẹ thứ hai là một thể kiểm lặn ba lần?
3. Trong tám lớp, hai lớp nào là các lớp bố mẹ và hai lớp nào là các trao đổi chéo kép? Vì sao các trao đổi chéo kép hiếm nhất?
4. Bạn tìm gene giữa từ các phép đếm thế nào, không cần tính toán gì?
5. Vì sao các lớp trao đổi chéo kép được tính là tái tổ hợp ở cả hai khoảng?
6. Hai khoảng của phép lai đã làm là 10 và 20 đơn vị bản đồ. Vì sao một phép đếm trực tiếp hai gene ngoài cho 27.6, không phải 30?
7. Sự nhiễu là gì? Hệ số trùng hợp là gì, và bạn tính nó từ tám phép đếm thế nào?
8. Trong phép lai đã làm, $c = 0.6$. Hãy nói thành lời con số đó có nghĩa gì cho các trao đổi chéo kép.
9. Vì sao một tần số tái tổ hợp không bao giờ vượt quá một nửa?
10. Hàm bản đồ là gì? Hai hàm Haldane và Kosambi khác nhau thế nào, và khi nào sự khác nhau quan trọng?
:::
