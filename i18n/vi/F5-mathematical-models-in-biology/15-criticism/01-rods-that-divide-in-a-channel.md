---
title: Những chiếc que phân chia trong một rãnh
source: content/F5-mathematical-models-in-biology/15-criticism/01-rods-that-divide-in-a-channel.md
source_hash: "1de03443"
translator: agent:f5-ch15
reviewed_by: ""
---

Hãy lấy tế bào đầu tiên của dòng đầu tiên ở 37 °C. Trong tấm ảnh lúc mới sinh, nó dài 2,10 µm. Nó lớn lên trong 33 phút, và ở tấm ảnh cuối trước khi tách ra, nó dài 4,73 µm. Tế bào con ở đầu kín dài 2,53 µm lúc mới sinh. Đây là năm đời đầu tiên, nối tiếp nhau [@tanouchi2017].

| Tế bào | Chiều dài lúc mới sinh (µm) | Chiều dài lúc phân chia (µm) | Lần sinh sau (µm) |
| --- | --- | --- | --- |
| 1 | 2,10 | 4,73 | 2,53 |
| 2 | 2,53 | 4,66 | 2,09 |
| 3 | 2,09 | 4,21 | 1,98 |
| 4 | 1,98 | 4,75 | 2,38 |
| 5 | 2,38 | 4,34 | 2,23 |

Số cuối của một dòng trong bảng là số đầu của dòng bên dưới. Đây là một quy tắc theo bước, như trong Chương 2, Những bước rời rạc, và mỗi bước là một thế hệ. @fig:f5-15-birth-to-birth cho thấy bước ấy.

::: mechanism mech:f5-15-birth-to-birth (Từ lần sinh này đến lần sinh sau)
1. Một chiếc que sinh ra với chiều dài $L_b$.
2. Nó lớn lên dọc theo trục. Bề rộng gần như không đổi, nên chiều dài cho biết kích thước của nó.
3. Ở chiều dài $L_d$ nó tách ra ở gần giữa.
4. Tế bào con ở đầu kín nhận phần $f$ của chiều dài. Nó là tế bào kế tiếp của dòng, và chiều dài của nó là $L_b$ kế tiếp.

::: figure fig:f5-15-birth-to-birth {fig=f5-15-birth-to-birth width=1 alt="Bốn khung, mỗi khung có đầu kín của một rãnh ở dưới. Khung a: một chiếc que ngắn, chiều dài của nó ghi là lúc mới sinh. Khung b: chiếc que dài hơn. Khung c: chiếc que dài hơn gấp đôi lúc mới sinh và thắt lại ở giữa, chiều dài ghi là lúc phân chia. Khung d: hai chiếc que ngắn, chiếc bên dưới ghi là lần sinh sau."}
Một thế hệ trong một rãnh có đầu kín ở dưới. Đây là hình vẽ, với các chiều dài theo đúng tỉ lệ của các số trung bình ở 37 °C. Tế bào con phía trên trong (d) về sau ra khỏi tầm nhìn, còn con bên dưới được theo dõi.
:::
:::

## Một chiếc đồng hồ trong tế bào

Điều gì bảo tế bào phân chia? Ý tưởng mộc mạc nhất là một chiếc đồng hồ. Mỗi tế bào chạy trong cùng một khoảng thời gian rồi phân chia. Trong lúc chạy, mỗi phút nó dài thêm cùng một tỉ lệ phần trăm. Cùng tỉ lệ phần trăm trong cùng thời gian cho cùng một hệ số. Gọi hệ số đó là $c$.

::: model mod:f5-15-timer (Quy tắc đồng hồ) {lean="none: a set of assumptions about cells, with no statement to prove"}
*Giả định.* Mỗi tế bào chạy cùng một khoảng thời gian từ lúc sinh đến lúc phân chia. Mỗi tế bào dài thêm cùng một tỉ lệ phần trăm mỗi phút. Tế bào con được theo dõi nhận phần $f$ của chiều dài. Những gì khác nhau giữa các tế bào là do ngẫu nhiên, và không phụ thuộc vào chiều dài lúc mới sinh.

*Quy tắc.*
$$ L_d = c\, L_b. $$ {#eq:f5-15-timer}

*Nó hỏng ở đâu.* Đó là điều chương này phải tìm ra.
:::

Trong tiếng Anh quy tắc này có tên là *timer*.

::: example ex:f5-15-fit-the-timer (Một con số, được khớp)
Với 11 040 tế bào ở 37 °C, chiều dài trung bình là $2.111$ µm lúc mới sinh và $4.548$ µm lúc phân chia. Vậy ta lấy
$$ c = \frac{4.548\ \text{µm}}{2.111\ \text{µm}} = 2.154. $$
Nếu không làm tròn các số trung bình thì được 2,155. Tế bào con được theo dõi nhận trung bình phần $0.464$, cũng từ dữ liệu ấy. Khi đó mô hình cho chiều dài ở lần sinh sau là
$$ 0.464 \times 2.154 \times 2.111\ \text{µm} = 2.11\ \text{µm}. $$
:::

Đó lại chính là chiều dài trung bình lúc mới sinh, nên dòng tế bào không dài ra cũng không ngắn đi. Hai nhiệt độ còn lại cũng ổn:

| Nhiệt độ | Số tế bào | Trung bình lúc mới sinh (µm) | Trung bình lúc phân chia (µm) | $c$ | $f$ | Lần sinh sau trong mô hình (µm) |
| --- | --- | --- | --- | --- | --- | --- |
| 37 °C | 11 040 | 2,11 | 4,55 | 2,155 | 0,464 | 2,11 |
| 27 °C | 3 726 | 1,70 | 3,70 | 2,170 | 0,461 | 1,71 |
| 25 °C | 4 485 | 2,07 | 4,51 | 2,173 | 0,460 | 2,07 |

Tế bào con được theo dõi nhận ít hơn một nửa chiều dài một chút. Các tấm ảnh không cho biết vì sao, và mô hình lấy phần ấy như nó vốn có. Hệ số gần như không nhúc nhích giữa 25 và 37 °C, dù thời gian từ lúc sinh đến lúc phân chia giảm từ 68 xuống 33 phút. Ở mỗi nhiệt độ, một hệ số được khớp cho các số trung bình với sai lệch không quá 0,01 µm. Người ta rất dễ muốn dừng lại ở đây.

## Một sự ăn khớp không thể trượt

Hãy nhìn lại xem điều gì đã được thử. Con số $c$ được làm ra từ hai số trung bình, nên nó cho số thứ hai từ số thứ nhất. Đó là phép tính số học. Còn lần sinh sau? Trong các dòng này, chiều dài trung bình không trôi đi trong suốt 70 thế hệ. Vậy dù tế bào làm gì ở bên trong, hệ số dài ra trung bình và phần trung bình của tế bào con phải triệt tiêu nhau: $c f = 1$, hoặc gần như thế. Tế bào có đồng hồ tuân theo điều này, tế bào có thước đo cũng vậy, và tế bào gieo xúc xắc cũng vậy.

Một phép thử mà mọi đối thủ đều qua được thì không cho bạn biết gì về các đối thủ. Vậy với mỗi sự ăn khớp, hãy hỏi: kết quả có thể ra khác không? Nếu câu trả lời là không, nó không được tính.

Trong Chương 14, Khớp mô hình với dữ liệu, việc [[model-fitting|khớp mô hình]] tìm những tham số đưa một mô hình cho trước đến gần dữ liệu nhất. Phép khớp coi dạng của mô hình là điều hiển nhiên. Giờ thì chính cái dạng ấy bị đem ra xét xử.

::: definition def:f5-15-model-criticism (Phê phán mô hình) {lean="none: a name for a way of working, with no statement to prove"}
**Phê phán mô hình** là việc tìm những chỗ mà một mô hình đã khớp và thế giới bất đồng với nhau. Nó xem khuôn mẫu của các chỗ sai, xem dữ liệu mà phép khớp chưa dùng, xem những con số và giả định mà kết quả dựa vào, và xem các mô hình đối thủ.
:::

Nhà thống kê George Box viết rằng việc học hỏi trong khoa học đi theo một vòng lặp của phê phán và ước lượng [@box1980]. Ước lượng là phép khớp. Phê phán đưa bạn quay lại để sửa mô hình, rồi bạn khớp lần nữa.

Phê phán không hỏi mô hình có đúng sự thật hay không. Quy tắc đồng hồ bỏ qua hàng nghìn loại phân tử, và không ai trách nó về chuyện đó. Phê phán hỏi mô hình sai ở đâu, sai bao nhiêu, và điều đó có quan trọng với câu hỏi của bạn hay không.

::: check chk:f5-15-could-it-fail
Một mô hình về cái ao có một tham số, là tốc độ tăng trưởng của bèo tấm. Một sinh viên chọn tốc độ này sao cho mô hình cho đúng diện tích thấy được vào ngày 10. Rồi sinh viên báo cáo: "Mô hình cho đúng diện tích của ngày 10." Đó có phải là một phép thử không? Hãy nêu một phép thử thật sự.
:::

::: check chk:f5-15-timer-by-hand
Dùng @eq:f5-15-timer với $c = 2.155$ cho tế bào 2 và 5 của bảng đầu tiên. Mô hình cho chiều dài lúc phân chia là bao nhiêu, và nó sai bao nhiêu?
:::
