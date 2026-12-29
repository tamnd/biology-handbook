---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/02-discrete-steps/summary.md
source_hash: "524fe6d9"
translator: agent:f5-ch02
reviewed_by: ""
---

@fig:f5-02-summary gói chương này trong ba bức tranh.

::: figure fig:f5-02-summary {fig=f5-02-summary width=1 alt="Ba phần. Phần a: một ô ghi bây giờ có mũi tên tới một ô ghi bước sau, một mũi tên đi vào ghi con non, một mũi tên đi ra ghi mất đi, và một mũi tên đứt nét có dấu trừ từ ô bây giờ tới con non. Phần b: bậc thang giữa một đường cong và một đường chéo dẫn tới một vòng tròn đặc. Phần c: đường xoắn ốc đi từ một vòng tròn rỗng ra một khung kín."}
(a) Một bước, với sự đông đúc kìm số con non lại. (b) Điểm bất động có độ lớn của độ dốc nhỏ hơn 1 thì hút. (c) Điểm có độ lớn của độ dốc lớn hơn 1 thì đẩy.
:::

Phương trình sai phân nhận trạng thái của bước này và cho trạng thái của bước sau (@def:f5-02-difference-equation). Với đàn sếu Aransas, đó là cuốn sổ ghi số chim mất đi và số con non đến (@sec:cranes-counted-each-winter).

Nếu số sinh ra và số mất đi tính trên mỗi con giữ nguyên, mỗi bước nhân số đếm với một hệ số $\lambda = 1 + b - d$, và $N_t = \lambda^t N_0$ (@der:f5-02-many-steps). Đàn sếu tăng theo hệ số 1,041 mỗi năm trong 62 mùa đông, còn từng năm riêng lẻ chạy từ 0,62 đến 1,33 (@sec:the-same-factor-each-year).

Sự đông đúc hạ mức tăng trên mỗi cá thể xuống. Nếu mức đó giảm theo đường thẳng, bạn được @eq:f5-02-crowding. Khi ít cây, nó lại là quy tắc cũ, và ở $K$ nó không thêm gì (@sec:a-year-with-a-crowd).

Biểu đồ mạng nhện đi trên đồ thị: tới đường cong, rồi ngang tới đường chéo. Điểm bất động nằm ở nơi đường cong cắt đường chéo, nên con số kế tiếp chính là con số này (@sec:walking-on-a-cobweb).

Ở gần một điểm bất động, mỗi bước nhân khoảng lệch với một số gần bằng độ dốc của đường cong. Nếu độ lớn của độ dốc nhỏ hơn 1, mọi điểm xuất phát đủ gần đều đi tới điểm bất động (@prop:f5-02-stable-fixed-point). Bãi cỏ đầy có độ dốc $2 - \lambda$ và ổn định khi $1 < \lambda < 3$ (@sec:the-slope-at-a-fixed-point).

Trên 3, quy tắc chạy theo các chu kì hai, bốn và tám năm, và từ khoảng 3,57 nó có thể hỗn loạn. Khi đó hai điểm xuất phát cách nhau một cây sẽ xa nhau sau 11 năm (@sec:two-year-cycles-and-chaos). Một dãy số đếm hoang dại không cho thấy chắc chắn đó là hỗn loạn hay ngẫu nhiên.

Trong các lọ mọt bột, một quy tắc với ba giai đoạn đã nói trước cách xử lí nào sẽ đứng yên, chạy theo chu kì hay trở nên hoang dại. Các số đếm khớp tốt với nó, và một mức nằm trên mức hỗn loạn lại đều đặn (@ev:f5-02-beetles, @sec:beetles-in-a-jar).

Một bước có thể thuộc về sự sống hoặc thuộc về người đếm. Nơi việc sinh ra rải ở mọi lúc, tốc độ hợp hơn (@sec:discrete-steps-across-scales). Điểm bất động không phải là chỗ chết, và $K$ không phải lúc nào cũng hút (@sec:discrete-steps-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| phương trình sai phân | @sec:cranes-counted-each-winter |
| điểm bất động | @sec:walking-on-a-cobweb |
| biểu đồ mạng nhện | @sec:walking-on-a-cobweb |
| hỗn loạn tất định | @sec:two-year-cycles-and-chaos |

## Kí hiệu

| Kí hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $N$ | số cá thể trong một quần thể | @sec:cranes-counted-each-winter |
| $t$ | số bước tính từ lần đếm đầu tiên | @sec:cranes-counted-each-winter |
| $b$ | số con non tính trên mỗi cá thể trong một bước | @sec:cranes-counted-each-winter |
| $d$ | số mất đi tính trên mỗi cá thể trong một bước | @sec:cranes-counted-each-winter |
| $\lambda$ | hệ số nhân của một bước | @sec:the-same-factor-each-year |
| $K$ | số cá thể mà ở đó sự đông đúc làm ngừng tăng trưởng | @sec:a-year-with-a-crowd |
| $f$ | quy tắc biến trạng thái này thành trạng thái kế tiếp | @sec:walking-on-a-cobweb |
| $x$ | trạng thái của mô hình sau một bước | @sec:the-slope-at-a-fixed-point |
| $m$ | số nằm giữa độ lớn của độ dốc và một | @sec:the-slope-at-a-fixed-point |
| $L$ | số ấu trùng | @sec:beetles-in-a-jar |
| $P$ | số nhộng | @sec:beetles-in-a-jar |
| $A$ | số con trưởng thành | @sec:beetles-in-a-jar |
| $c$ | độ mạnh của việc ăn thịt đồng loại trong một bước | @sec:beetles-in-a-jar |

## Nhớ lại

Hai câu cuối trở lại các chương trước.

::: check chk:f5-02-recall
1. Phương trình sai phân là gì, và bạn còn cần gì nữa để chạy nó?
2. $\lambda$ biểu thị điều gì, nói theo số con non và số mất đi?
3. Viết số đếm sau $t$ bước khi mỗi bước có cùng một hệ số.
4. Quy tắc đông đúc giả định gì về mức tăng trên mỗi cây?
5. Điểm bất động là gì? Nêu cả hai điểm bất động của quy tắc đông đúc.
6. Độ dốc tại một điểm bất động là $-1.3$. Điểm đó hút hay đẩy, và chuyến đi là bậc thang hay đường xoắn ốc?
7. Một con số tăng theo hệ số nào sau mười lần nhân đôi? (Tập F1, Tăng trưởng.)
8. Giả định của một mô hình là gì, và vì sao phải viết nó ra? (Chương 1, Mô hình dùng để làm gì.)
:::
