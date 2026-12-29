---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/09-two-species/summary.md
source_hash: "4dc6be01"
translator: agent:f5-ch09
reviewed_by: ""
---

@fig:f5-09-summary gói chương này trong ba bức tranh.

::: figure fig:f5-09-summary {fig=f5-09-summary width=1 alt="Phần a: một ô con mồi và một ô kẻ săn mồi, với một mũi tên đứt nét có dấu cộng từ con mồi tới kẻ săn mồi và một mũi tên đứt nét có dấu trừ đi ngược lại. Phần b: ba vòng kín quanh một điểm, với các mũi tên quay ngược chiều kim đồng hồ. Phần c: một vòng dày quanh một điểm rỗng; một lượt chạy từ trong và một lượt từ ngoài đều kết thúc trên vòng đó."}
(a) Nhiều con mồi hơn, nhiều kẻ săn mồi hơn; nhiều kẻ săn mồi hơn, ít con mồi hơn. (b) Cặp đơn giản nhất: mỗi điểm bắt đầu giữ vòng riêng của nó. (c) Con mồi có giới hạn và kẻ săn mồi biết no: một vòng cho mọi điểm bắt đầu.
:::

Volterra trả lời một câu hỏi về cá mập ngoài chợ bằng hai phương trình. Giả định chính của chúng là số lần gặp tăng theo tích của hai con số (@sec:sharks-in-a-wartime-fish-market).

Trong @mod:f5-09-lotka-volterra cả hai loại đứng yên ở $x^* = c/d$ và $y^* = a/b$. Từ mọi điểm bắt đầu khác, chúng đi vòng qua bốn phần, và kẻ săn mồi đạt đỉnh sau con mồi (@sec:two-equations-for-hunter-and-prey).

Dọc theo mỗi lượt chạy, $V = dx - c \ln x + by - a \ln y$ giữ nguyên (@prop:f5-09-conserved). Vậy các vòng đều khép kín, và một cú đẩy dời lượt chạy sang một vòng khác vĩnh viễn. Một vòng nhỏ mất $2\pi/\sqrt{ac}$ (@sec:a-quantity-that-hunter-and-prey-keep).

Trung bình trong một vòng chính là các con số đứng yên. Đánh bắt cả hai loại nâng trung bình của con mồi và hạ trung bình của kẻ săn mồi. Các khu chợ chỉ về hướng đó, và chúng không chứng minh nó (@sec:less-fishing-more-sharks).

Số da của thỏ và linh miêu có các vòng khoảng mười năm. Nhưng các đỉnh không đều nhau, và vài vòng quay sai chiều. Hàng rào, thức ăn và một hòn đảo không có linh miêu cho thấy hai loài là chưa đủ (@sec:do-hares-and-lynx-obey).

Giới hạn cho con mồi làm lượt chạy xoắn vào trong. Kẻ săn mồi cần thời gian cho một bữa ăn thì khuấy nó lên, và khi con mồi có nhiều thức ăn, bạn được một chu trình giới hạn. Trong bình của Gause, một vòng mất 8 ngày, còn công thức nói 9,4 (@sec:a-hunter-that-gets-full).

Hai loài cùng một thức ăn đẩy nhau xuống. Một loài vào được khi nó hiếm, nếu đám đông của loài kia chừa chỗ cho nó. *Paramecium aurelia* làm được, còn *P. caudatum* chìm xuống (@sec:two-that-share-one-food).

Cùng những phương trình ấy dùng được từ một cái bình đến nửa lục địa (@sec:two-species-across-scales). Hai đường cong lần lượt lên xuống là một gợi ý, không phải một chứng minh (@sec:two-species-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| đại lượng bảo toàn | @sec:a-quantity-that-hunter-and-prey-keep |

## Kí hiệu

| Kí hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $x$ | số con mồi, hoặc số cá thể của loài thứ nhất | @sec:two-equations-for-hunter-and-prey |
| $y$ | số kẻ săn mồi, hoặc số cá thể của loài thứ hai | @sec:two-equations-for-hunter-and-prey |
| $a$ | số sinh trừ số chết vì nguyên nhân khác của con mồi, tính trên mỗi cá thể | @sec:two-equations-for-hunter-and-prey |
| $b$ | tốc độ một kẻ săn mồi dọn sạch con mồi trên đồng | @sec:two-equations-for-hunter-and-prey |
| $c$ | tốc độ chết của kẻ săn mồi, tính trên mỗi cá thể | @sec:two-equations-for-hunter-and-prey |
| $d$ | số kẻ săn mồi con sinh ra trên mỗi kẻ săn mồi cho mỗi đơn vị con mồi | @sec:two-equations-for-hunter-and-prey |
| $x^*$ | số con mồi khi đứng yên | @sec:two-equations-for-hunter-and-prey |
| $y^*$ | số kẻ săn mồi khi đứng yên | @sec:two-equations-for-hunter-and-prey |
| $V$ | đại lượng mà cặp phương trình đơn giản nhất giữ nguyên | @sec:a-quantity-that-hunter-and-prey-keep |
| $T$ | thời gian của một vòng | @sec:a-quantity-that-hunter-and-prey-keep |
| $f$ | phần bị đánh bắt trong một đơn vị thời gian | @sec:less-fishing-more-sharks |
| $h$ | thời gian một kẻ săn mồi cần cho một bữa ăn | @sec:a-hunter-that-gets-full |
| $S$ | phần thời gian kẻ săn mồi dành để tìm mồi | @sec:a-hunter-that-gets-full |
| $K$ | mức mà ở đó sự đông đúc làm ngừng tăng trưởng | @sec:a-hunter-that-gets-full |
| $\alpha$ | chỗ mà một cá thể loài thứ hai chiếm, tính theo cá thể loài thứ nhất | @sec:two-that-share-one-food |
| $\beta$ | chỗ mà một cá thể loài thứ nhất chiếm, tính theo cá thể loài thứ hai | @sec:two-that-share-one-food |

## Nhớ lại

Hai câu cuối trở lại các chương trước.

::: check chk:f5-09-recall
1. Viết hai phương trình và nói mỗi số hạng bằng lời.
2. Phương pháp gặp gỡ giả định điều gì?
3. Kẻ săn mồi và con mồi đứng yên ở những con số nào?
4. Vòng quay theo chiều nào, khi con mồi nằm trên trục ngang, và loài nào đạt đỉnh trước?
5. Viết đại lượng bảo toàn. Nó cần điều kiện gì?
6. Một mùa đông khắc nghiệt làm con mồi của cặp đơn giản nhất còn một nửa. Sau đó lượt chạy làm gì?
7. Đánh bắt cả hai loại làm gì với hai trung bình?
8. Chuyện gì xảy ra với các vòng khi con mồi có giới hạn?
9. Một loại thuốc rời khỏi máu với tốc độ tỉ lệ với lượng đang có. Viết phương trình, và thời gian cho đến khi còn một nửa. (Chương 3, Tốc độ thay đổi.)
10. Một chu trình giới hạn khác một vòng của cặp đơn giản nhất ở chỗ nào? (Chương 8, Nhịp điệu.)
:::
