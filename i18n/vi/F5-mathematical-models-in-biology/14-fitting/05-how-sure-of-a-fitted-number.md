---
title: "Chắc tới đâu về một con số được khớp?"
source: content/F5-mathematical-models-in-biology/14-fitting/05-how-sure-of-a-fitted-number.md
source_hash: "996f3af5"
translator: agent:f5-ch14
reviewed_by: ""
---

Một ô nấm men có năm tế bào. Từ ô ấy bạn sẽ nói "trung bình khoảng năm". Bạn có dám đặt cược tiền lương vào đó không? Bảng của mục trước cho thấy 3 và 8 cũng không vô lí. Sau 400 ô thì bạn dám đặt vào 4,7.

Một phép khớp trung thực đi kèm một khoảng: *giữ lại mọi giá trị của tham số giải thích dữ liệu tốt gần bằng giá trị tốt nhất*. Nhưng thế nào là "gần bằng"?

## Xuống đồi bao xa?

Hãy vẽ $\ln L$ theo tham số. Đó là một ngọn đồi, và giá trị tốt nhất ở trên đỉnh. Một giá trị ở cạnh đỉnh một chút có $\ln L$ thấp hơn một chút. Ta giữ mọi giá trị cho tới một độ tụt nhất định.

Hãy dùng đường cong hình chuông để tìm độ tụt ấy. Với một đường cong chuẩn, 95 phần trăm nằm trong vòng 1,96 độ lệch chuẩn quanh điểm giữa (Tập F4). Ở đó số mũ là $-1.96^2/2 = -1.92$. Vậy quy tắc là: giữ mọi giá trị có $\ln L$ thấp hơn đỉnh nhiều nhất 1,92. Trong một chuỗi dài các thí nghiệm, một khoảng như vậy bắt được giá trị thật chừng 95 lần trong 100. Đây là một [[confidence-interval>|khoảng tin cậy]] 95 phần trăm. Khi dữ liệu ít thì con số 95 chỉ là gần đúng, và Math 3.0, Tập P7, có định lí đứng sau nó.

::: example ex:f5-14-yeast-interval (400 ô nấm men)
Trung bình 4,5 còn nằm trong khoảng không? Với $n = 400$ và $T = 1872$, @eq:f5-14-log-likelihood cho độ tụt so với đỉnh ở 4,68:

$$ -400\,(4.5 - 4.68) + 1872\,\ln\frac{4.5}{4.68} = 72.0 - 73.4 = -1.4 . $$

Như vậy là tụt chưa tới 1,92 so với đỉnh, nên 4,5 được ở lại. Với 4,4, cũng phép tính ấy cho $-3.5$, và 4,4 bị loại. Hai biên nằm ở 4,47 và 4,90.
:::

Khoảng này co lại ra sao theo công sức? Hãy làm như thế cho một ô, cho 20 ô của hàng đầu và cho cả 400 ô [@student1907]:

| Số ô | Số tế bào | Trung bình tốt nhất | Khoảng |
| --- | --- | --- | --- |
| 1 | 5 | 5,0 | 1,8 đến 10,8 |
| 20 | 91 | 4,55 | 3,7 đến 5,6 |
| 400 | 1 872 | 4,68 | 4,47 đến 4,90 |

Từ 20 tới 400 ô, công sức gấp 20 lần, còn khoảng thì hẹp đi khoảng 4,5 lần. Đó là căn bậc hai của 20. Muốn khoảng hẹp đi một nửa, bạn cần dữ liệu gấp bốn.

## Khoảng của điểm nửa

Với các ống, @eq:f5-14-normal-likelihood biến độ tụt thành độ tăng. Nếu $\ln L$ được phép tụt 1,92 thì độ lệch được phép tăng $2\sigma^2 \times 1.92 = 3.84\,\sigma^2$. Với $\sigma^2 = 0.452$ từ @ex:f5-14-average-gap, đó là 1,73. Vậy vạch chắn nằm ở $2.26 + 1.73 = 3.99$.

Hãy quay lại bảng của @sec:the-smallest-misfit. Các điểm nửa 17, 18 và 19 nằm dưới vạch. Hai giá trị 16 và 20, với 4,05 và 4,10, nằm trên vạch một chút xíu. Tìm kĩ thì hai biên ở 16,0 và 19,9 (@fig:f5-14-interval).

::: figure fig:f5-14-interval {fig=f5-14-interval width=1 alt="Phần a: một ngọn đồi, logarit của độ hợp lí theo trung bình từ 4,2 đến 5,2, với đỉnh ở 4,68. Một đường đứt nét nằm ngang thấp hơn đỉnh 1,92, và hai đường chấm đi từ sườn đồi xuống 4,47 và 4,90. Phần b: một thung lũng, độ lệch theo điểm nửa từ 14 đến 22, với điểm thấp nhất ở 17,9. Một đường đứt nét nằm ngang ở 3,99 cắt nó, và hai đường chấm đi xuống 16,0 và 19,9."}
Cùng một quy tắc, dùng hai lần. (a) Nấm men trong 400 ô: giữ những gì thấp hơn đỉnh nhiều nhất 1,92. (b) Invertase trong bảy ống: giữ những gì cao hơn đáy nhiều nhất $3.84\,\sigma^2$. Dữ liệu từ [@student1907; @michaelis1913].
:::

Giờ hãy nhìn lại @sec:the-old-straight-line-plot. Ở đó, 10 000 thí nghiệm tự tạo cho các điểm nửa từ 16,0 đến 19,9. Hai con đường dẫn tới cùng một khoảng. Đường này hỏi giá trị nào giải thích *chính dữ liệu này* tốt gần bằng giá trị tốt nhất. Đường kia hỏi giá trị tốt nhất nhảy bao xa khi thí nghiệm được làm lại.

Có một bước hơi liều. Ta đã lấy $\sigma$ từ chính bảy ống ấy, mà năm phần dư thì không xác định nó tốt lắm. Bảng $t$ trong Tập F4 tính tới điều này và nới khoảng ra thành 15,5 đến 20,6.

## Một phép thử giữa các thí nghiệm

Nếu điểm nửa thuộc về enzyme thì một thí nghiệm khác với cùng enzyme phải cho kết quả ăn khớp, trong phạm vi các khoảng.

::: evidence ev:f5-14-same-enzyme (Điểm nửa có thuộc về enzyme không?)
*Câu hỏi.* Điểm nửa được khớp mô tả enzyme, hay chỉ mô tả những cái ống trước mặt ta?

*Phương pháp.* Ba loạt của @rem:f5-14-three-series, ở 25 °C và với hai lượng enzyme [@michaelis1913]. Chúng tôi khớp từng loạt bằng bình phương tối thiểu, bỏ ống đặc nhất ở loạt 2 và 4, và lấy mỗi khoảng với $\sigma$ của riêng nó.

*Đối chứng.* Lượng enzyme thay đổi, nên tốc độ cao nhất phải khác nhau. Điều này kiểm tra rằng phép khớp nhìn thấy được một sự khác biệt.

*Kết quả.* Các điểm nửa là 17,9 (16,0 đến 19,9), 17,8 (15,3 đến 20,7) và 20,6 (14,6 đến 27,8). Ba khoảng chồng lên nhau, và 18 nằm trong cả ba. Các tốc độ cao nhất là 39, 80 và 40.

*Loại trừ.* Nó loại trừ việc điểm nửa đi theo lượng enzyme.

*Còn bỏ ngỏ.* Hai điểm bị bỏ ra, vì trong đường đặc tốc độ giảm mà quy luật thì không giảm được. Bài báo không cho lần lặp lại nào, nên độ lớn của sai số được lấy từ các phần dư. Một sai số mà mọi loạt đều có, như một nhiệt kế sai, thì vẫn nằm khuất.
:::

## Điều mà khoảng không nói

Khoảng trả lời một câu hỏi: những giá trị nào của tham số phù hợp với dữ liệu này, *nếu mô hình và các sai số đúng như ta đã nói*?

Hãy khớp thí nghiệm 4 cùng với ống đặc nhất của nó, điểm nửa tốt nhất là 14,0. Bỏ ống ấy ra thì là 20,6. Không khoảng nào tính từ bên trong mô hình cảnh báo bạn điều đó. Bạn thấy nó trong các phần dư: chúng nhảy quanh số không, hay đi theo một khuôn mẫu? Chương 15, Phê phán mô hình, bắt đầu từ đó.

::: remark rem:f5-14-reporting (Báo cáo một phép khớp thế nào)
Hãy nêu mô hình, các con số tốt nhất kèm đơn vị, khoảng và cách bạn tìm ra khoảng. Hãy nói phép khớp dùng bao nhiêu điểm dữ liệu, bạn đã bỏ gì và vì sao. Thêm một hình vẽ đường cong trên các điểm. "Điểm nửa \qty{17.9}{mmol/L}, khoảng 95 phần trăm 16,0 đến 19,9, bảy ống, bình phương tối thiểu, không bỏ ống nào."
:::

::: check chk:f5-14-is-it-in
Độ lệch ứng với điểm nửa 15 là 6,70. Số 15 có nằm trong khoảng 95 phần trăm không? Ở đó $\ln L$ thấp hơn đỉnh bao nhiêu? Dùng $\sigma^2 = 0.452$.
:::

::: check chk:f5-14-half-the-range
Một sinh viên đếm 100 ô và tìm được một khoảng rộng 0,85 cho trung bình. Cần bao nhiêu ô để đưa bề rộng xuống khoảng 0,2?
:::
