---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/07-switches/summary.md
source_hash: "b33ed077"
translator: agent:f5-ch07
reviewed_by: ""
---

@fig:f5-07-summary chứa cả chương: vòng, các giao điểm và đường về.

::: figure fig:f5-07-summary {fig=f5-07-summary width=1 alt="Ba phần. Phần a: một ô ghi protein, một mũi tên nét liền đi vào, một mũi tên nét liền đi ra, và một mũi tên đứt nét mang dấu cộng từ ô quay về chỗ tạo ra. Phần b: một đường cong hình chữ S và một đường thẳng gặp nhau ở ba điểm, ghi tắt, ranh giới và bật. Phần c: một đường cong gập với một mũi tên đi lên ở chỗ quay lại bên phải và một mũi tên đi xuống ở chỗ quay lại bên trái."}
(a) Một protein giúp tạo ra chính nó: một vòng dương tính. (b) Lượng tạo ra và lượng mất đi bằng nhau ở ba chỗ, và hai chỗ là ổn định. (c) Tín hiệu bật tế bào ở một giá trị cao và tắt nó ở một giá trị thấp.
:::

Một bình ở mức 30 phần trăm lượng enzyme đầy đủ có thể chứa 30 vi khuẩn đầy và 70 vi khuẩn rỗng trong mỗi trăm con. Giá trị trung bình không cho thấy điều này, còn cách để mỗi ống một vi khuẩn thì cho thấy. Cả hai trạng thái kéo dài ở một tín hiệu thấp dù các phân tử đầu tiên của chúng đã mất (@ev:f5-07-one-by-one, @sec:a-flask-that-says-half).

[Vòng điều hoà ngược]{.idx} là một chuỗi ảnh hưởng khép kín (@def:f5-07-feedback-loop). Số dấu trừ chẵn làm vòng dương tính, số lẻ làm vòng âm tính. Một mô hình có một ô và một vòng âm tính có một trạng thái dừng (@prop:f5-07-one-rest), nên nó không có trí nhớ (@sec:a-feedback-loop-has-a-sign).

[Tính lưỡng ổn]{.idx} là tính chất có hai trạng thái ổn định trong cùng một điều kiện (@def:f5-07-bistability). Trong @mod:f5-07-self-switch, nó có mặt khi không có tín hiệu nếu $q = k/(g\,K_\mathrm{half})$ lớn hơn 2. Vòng phải dương tính, có chỗ cong và mạnh. Chỉ tín hiệu nào đưa được tế bào qua ranh giới mới có tác dụng lâu dài (@sec:two-stable-states-of-a-switch).

[Hiện tượng trễ]{.idx} là sự phụ thuộc của trạng thái vào quá khứ: công tắc chuyển ở một tín hiệu trên đường lên và ở một tín hiệu thấp hơn trên đường xuống (@def:f5-07-hysteresis). Vòng yếu cần một tín hiệu thấp để vẫn bật, còn vòng mạnh thì không cần. Ở vi khuẩn sống, hai ngưỡng là 30 và 3 micromol TMG mỗi lít (@ev:f5-07-hysteresis). Sự chậm khép lại khi bạn chờ, còn hiện tượng trễ thì không (@sec:the-way-up-is-not-the-way-down).

Hai protein ức chế chặn lẫn nhau cũng làm thành một vòng dương tính. Ba trạng thái dừng suy ra từ một phép phân tích thành thừa số (@der:f5-07-toggle), và một công tắc dựng theo bản thiết kế này vẫn bật sau khi tín hiệu mất (@ev:f5-07-toggle, @sec:a-switch-of-two-repressors).

Một quả trứng ếch chín trọn vẹn hoặc không chín, dù cả nhóm trứng đáp ứng mềm (@ev:f5-07-single-eggs). Có vòng thì nó không quay lại. Khi vòng bị cắt, nó quên (@sec:an-egg-that-cannot-go-back). Một lần phân chia và một cái hồ có cùng hình dạng ấy (@sec:switches-across-scales).

Vậy một tế bào vẫn bật sau khi tín hiệu đã mất khi thứ nó tạo ra giữ cho việc tạo ra tiếp diễn.

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| vòng điều hoà ngược | @sec:a-feedback-loop-has-a-sign |
| tính lưỡng ổn | @sec:two-stable-states-of-a-switch |
| hiện tượng trễ | @sec:the-way-up-is-not-the-way-down |

## Kí hiệu

| Kí hiệu | Nghĩa | Đơn vị trong chương này |
| --- | --- | --- |
| $x$, $y$ | số bản sao của một protein trong một tế bào | một con số |
| $t$ | thời gian | giờ |
| $s$ | lượng tạo ra do tín hiệu | bản sao mỗi giờ |
| $k$ | mức trần của lượng tạo ra nhờ vòng | bản sao mỗi giờ |
| $g$ | tốc độ mất cho mỗi bản sao | mỗi giờ |
| $K_\mathrm{half}$ | số bản sao mà tại đó lượng tạo ra đạt nửa mức trần | một con số |
| $u$ | số bản sao, đếm bằng điểm nửa | một con số |
| $q$ | $k/(g\,K_\mathrm{half})$, độ mạnh của vòng | một con số |
| $n$ | số mũ Hill, bằng 2 với các cặp | một con số |

## Nhắc lại

::: check chk:f5-07-recall
1. Vì sao giá trị trung bình của một bình không cho thấy được các tế bào của nó có bật một nửa hay không?
2. Novick và Weiner đo từng vi khuẩn bằng cách nào?
3. Bạn tìm dấu của một vòng bằng cách nào?
4. Ngoài dấu, một vòng cần hai điều gì để giữ hai trạng thái?
5. Vì sao không tìm thấy trạng thái nằm giữa bật và tắt trong một bình?
6. Nồng độ duy trì là gì trong bức tranh của đường cong gập?
7. Bạn phân biệt hiện tượng trễ với sự chậm bằng cách nào?
8. Một protein được tạo ra ở tốc độ $k$ và mất đi ở tốc độ $g$ cho mỗi bản sao. Nó dừng ở đâu, và số nào trong hai số ấy định ra thời gian để tới đó? (Chương 3.)
9. Điều gì làm một trạng thái dừng trên đường pha ổn định? (Chương 5.)
10. Số mũ Hill bằng 2 nói gì về sự liên kết? (Chương 6.)
:::
