---
title: Rẽ nhánh và vòng lặp qua các thang bậc
source: content/F6-programming-for-biologists/03-choices-and-loops/07-choices-and-loops-across-scales.md
source_hash: "10aeb26f"
translator: agent:f6-ch03
reviewed_by: ""
---

Một câu hỏi, hỏi đi hỏi lại, là một phần lớn trong công việc hằng ngày của sinh học. Cái thay đổi là thứ nằm trên bàn, và nó có bao nhiêu.

| Thứ nằm trên bàn | Bao nhiêu | Mỗi giây xem một thứ thì mất |
| --- | --- | --- |
| Hạt trong một quả đậu đầy | khoảng 8 | 8 giây |
| Hạt trong lần đếm hạt trơn và hạt nhăn của Mendel [@mendel1866] | 7 324 | khoảng 2 giờ |
| Ngăn kéo bịa ra của chúng ta | 10 000 | gần 3 giờ |
| Chữ cái của phage lambda [@sanger1982] | 48 502 | khoảng 13 giờ |
| Chữ cái của một hệ gene người [@nurk2022] | 3 055 triệu | khoảng 97 năm |

Các khoảng thời gian là do chúng tôi tự tính, không nghỉ để ngủ.

Giữa ngăn kéo và hệ gene người là một thừa số khoảng 300 000. Chương trình cho cái thứ hai không dài hơn chương trình cho cái thứ nhất. Con số sau `range` thay đổi, còn các dòng trong vòng lặp ở lại. Nhưng khối lượng công việc tăng theo con số ấy, với máy cũng vậy. Chương 13, Tốc độ, đo xem nó tăng thế nào.

Sinh vật cũng lặp lại các bước. Trong tế bào, cỗ máy dựng protein, ribosome, đọc một thông điệp và thêm một thành phần vào chuỗi, rồi dịch đi và làm lại y như thế. Trông nó giống một vòng lặp, nhưng sự giống nhau dừng ở đó. Không ai viết sẵn các bước cho ribosome, nó không có ô nào để đếm, và thỉnh thoảng nó mắc lỗi.

Có một mối nguy lớn dần theo quy mô. Với tám hạt đậu, bạn nhìn ra hạt lạ. Với ba tỉ chữ cái, không còn ai nhìn từng vòng nữa, và một lỗi trong quy tắc được lặp lại ba tỉ lần. Vậy bàn càng lớn thì việc thử vòng lặp trên một trường hợp nhỏ trước càng quan trọng.

::: check chk:f6-03-lambda-by-hand
Hãy kiểm tra một dòng của bảng: 48 502 giây là bao nhiêu giờ? Và nếu mỗi ngày làm tám giờ, bạn sẽ xong vào ngày thứ mấy?
:::
