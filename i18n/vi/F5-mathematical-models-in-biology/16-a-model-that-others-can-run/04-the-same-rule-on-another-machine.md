---
title: Cùng quy tắc trên một cái máy khác
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/04-the-same-rule-on-another-machine.md
source_hash: "9406260d"
translator: agent:f5-ch16
reviewed_by: ""
---

Trong một cái bình có một loài vi khuẩn lam, một trong những tế bào xanh tí hon có thể nhuộm màu cả mặt ao, và nó làm ra một hợp chất chưa ai thấy bao giờ. Để tìm hình dạng của phân tử, các nhà hoá học tính xem mỗi hình dạng có thể có sẽ trả lời ra sao trong từ trường, rồi so với phép đo. Phép tính kết thúc bằng một chương trình nhỏ gom kết quả từ nhiều tệp. Năm 2019, Jayanti Bhandari Neupane và cộng sự đưa cùng các tệp cho cùng chương trình trên bốn máy tính [@bhandari2019].

::: evidence ev:f5-16-four-computers (Cùng các tệp có cho cùng con số ở mọi nơi không?)
*Câu hỏi.* Một chương trình đã công bố có cho cùng kết quả trên các máy tính khác nhau không?

*Phương pháp.* Nhóm chạy một chương trình, với một bộ tệp đầu vào cho cùng một phân tử, trên hai phiên bản của hệ Mac, trên Windows và trên Linux. Kết quả là một danh sách số, mỗi nguyên tử carbon một số, tính bằng phần triệu [@bhandari2019].

*Đối chứng.* Ngoài máy tính ra không có gì thay đổi. Các tệp và các dòng của chương trình đều như nhau.

*Kết quả.* Với nguyên tử carbon thứ nhất, hai máy cho 173,2, một máy cho 172,7 và một máy cho 172,4. Rồi nhóm thêm một dòng xếp các tệp theo một thứ tự cố định, và một phép thử xem các tệp có thuộc về nhau không. Sau đó mọi hệ máy đều cho cùng các con số.

*Loại trừ.* Lí do không nằm ở hoá học, cũng không ở việc làm tròn. Chương trình xin máy tính một danh sách tệp, và nó coi như danh sách ấy đã được xếp thứ tự. Có hệ máy xếp, có hệ máy không. Thế là chương trình ghép nhầm các tệp, và nó không hề kêu.

*Còn bỏ ngỏ.* Bao nhiêu kết quả đã công bố bị chuyện này chạm đến, bài báo không đếm. Kết luận của chính nhóm về phân tử của họ thì không đổi.
:::

Nửa đơn vị trong 173 trông chẳng là gì. Nhưng với những phân tử như thế, một khác biệt nhỏ có thể quyết định bạn tin vào hình dạng nào trong hai. Chương trình có một giả định mà không ai viết ra: *các tệp đến theo thứ tự*. Những cái máy chạy các tốc độ thay đổi có hai giả định thuộc loại này mà bạn nên biết.

## Bước đi là một phần của mô hình

Tốc độ thay đổi nói cây lớn nhanh đến đâu *vào lúc này*. Một máy tính đi tới trong thời gian phải bước từng bước, và trong mỗi bước nó phải giả định điều gì đó về tốc độ. Quy tắc đơn giản nhất giữ nguyên tốc độ lúc đầu cho cả bước. Bạn đi những *bước thẳng* như thế khi điền một bảng bằng tay.

Hãy lấy cây hướng dương ở 8,92 xentimét, với 0,834 xentimét mỗi ngày. Một bước thẳng dài 7 ngày cho $8.92 + 7 \times 0.834 = 14.76$. Đường cong thật có 17,00 vào ngày 7, vì trong tuần ấy cây lớn mỗi lúc một nhanh, và bước thẳng không nhận ra. @fig:f5-16-step-size cho thấy cả mùa hè.

::: figure fig:f5-16-step-size {fig=f5-16-step-size width=1 alt="Hai khung. a, chiều cao tính bằng xentimét từ 0 đến 280 theo số ngày từ 0 đến 84. Đường liền là đường cong chính xác. Một đường đứt nét gấp khúc, bước thẳng 7 ngày, chạy thấp hơn nó nhiều từ ngày 14 đến ngày 63, và đến gần nó vào ngày 84. Một đường chấm, bước thẳng 1 ngày, chạy hơi thấp hơn đường liền. Một khung nhỏ nằm quanh ngày 28. b, bên trong khung nhỏ ấy, từ ngày 26 đến ngày 30: vào ngày 28 đường liền ở 90, đường chấm ở 85 và đường đứt nét ở 61."}
Một quy tắc, một bộ con số, ba cách chạy. (a) Cả mùa hè. (b) Bên trong khung nhỏ, phóng to. Không đường nào có tham số sai.
:::

| Cách đi tới | Bước, ngày | Chiều cao ngày 28, cm |
| --- | --- | --- |
| bước thẳng | 7 | 61,45 |
| bước thẳng | 1 | 84,86 |
| bước thẳng | 0,1 | 89,52 |
| bước thẳng | 0,01 | 90,00 |
| một quy tắc nhìn bốn lần trong mỗi bước | 7 | 89,97 |
| một quy tắc nhìn bốn lần trong mỗi bước | 1 | 90,06 |
| công thức đóng | không có | 90,06 |

: Vẫn cây hướng dương ấy với những bước khác. Quy tắc nhìn bốn lần được gọi là phương pháp Runge và Kutta. {#tbl:f5-16-steps}

Hãy đi xuống bốn hàng đầu. Mỗi lần bước ngắn đi mười lần, từ 1 xuống 0,1 rồi 0,01, sai số cũng nhỏ đi khoảng mười lần: 5,2, rồi 0,54, rồi 0,05. Điều này cho bạn một phép thử không cần công thức đóng. *Lấy nửa bước và chạy lại. Nếu kết quả xê dịch thì bước còn quá dài.* Rồi hãy nhìn các hàng có quy tắc tốt hơn. Nó nhìn tốc độ một lần ở đầu, hai lần ở giữa và một lần ở cuối mỗi bước. Với những bước dài cả tuần, nó vẫn gần hơn bước thẳng dài một giờ. Toán 3.0, Tập C1, bàn về các quy tắc như thế và sai số của chúng.

Vậy "chúng tôi giải các phương trình trên máy tính" là chưa đủ để trao lại. Hãy viết bạn dùng quy tắc nào và bước nào, và nói rằng nửa bước cho cùng các chữ số. Hãy thử với `logistic`, chương trình của Chương 4, Giới hạn của tăng trưởng, nơi bạn được tự chọn độ dài của bước.

## Không chia cho không

Một con mực bỏ chạy, và một xung chạy dọc dây thần kinh to nhất của nó. Trong những năm 1950, Kenneth Cole và cộng sự đưa các phương trình của Hodgkin và Huxley cho dây thần kinh này [@hodgkin1952] vào SEAC, một máy tính điện tử được dựng năm 1950 [@cole1955]. Máy cần khoảng nửa giờ cho năm phần nghìn giây trong đời của dây thần kinh [@moore2010]. Và nó tìm ra một điều mới: ở ngưỡng có một mép sắc, trên đó dây thần kinh sẽ đứng yên, không phóng xung mà cũng không nghỉ.

Richard FitzHugh nghi ngờ cái mép ấy. FitzHugh và John Moore xem lại những gì họ đưa cho máy, và vẽ các tốc độ của phương trình thành đường cong. Gần một điện thế nhất định, các đường cong nhảy loạn xạ [@moore2010]. Trong các phương trình có một biểu thức dạng
$$ f(z) = \frac{z}{\mathrm{e}^z - 1}. $$ {#eq:f5-16-zero-over-zero}

Tại $z = 0$ nó nói $0/0$, và không máy nào làm được điều đó. Người viết chương trình biết chuyện này và đã đặt sẵn một giá trị cho riêng điểm ấy. Nhưng *gần* điểm ấy, máy trừ 1 khỏi một số gần bằng 1, và chỉ còn lại các chữ số cuối cùng. @tbl:f5-16-few-digits cho thấy điều đó với một máy tính chỉ giữ ba chữ số thập phân của $\mathrm{e}^z$.

| $z$ | $\mathrm{e}^z$, ba chữ số thập phân | $z/(\mathrm{e}^z - 1)$ tính từ đó | Giá trị thật |
| --- | --- | --- | --- |
| 0,5 | 1,649 | 0,770 | 0,771 |
| 0,05 | 1,051 | 0,98 | 0,975 |
| 0,0016 | 1,002 | 0,8 | 0,999 |
| 0,0014 | 1,001 | 1,4 | 0,999 |
| 0,0004 | 1,000 | không có giá trị | 1,000 |

: Gần như không chia cho gần như không. Đây là một cách làm nảy ra những giá trị loạn xạ. Bài hồi kí không nói SEAC giữ bao nhiêu chữ số ở chỗ này. {#tbl:f5-16-few-digits}

Đường cong thật đi êm qua chỗ ấy, và giá trị của nó ở đó là 1. Năm 1959, FitzHugh và Antosiewicz, một trong các tác giả của bài báo đầu, công bố bản sửa. Cái mép sắc là sản phẩm của chương trình, còn hình dạng của xung thần kinh thì hầu như không bị ảnh hưởng [@fitzhugh1959; @kolata2007]. Lỗi không nằm ở phương trình nào của Hodgkin và Huxley. Nó nằm trên đường từ phương trình đến cái máy.

Bạn có thể đi vòng qua chỗ ấy. Với $\mathrm{e}^z \approx 1 + z + z^2/2$ khi $z$ nhỏ, phần dưới của @eq:f5-16-zero-over-zero xấp xỉ $z(1 + z/2)$, và
$$ \frac{z}{\mathrm{e}^z - 1} \approx \frac{1}{1 + z/2} \approx 1 - \frac{z}{2}. $$ {#eq:f5-16-small-z}
Máy tính ngày nay giữ khoảng 15 chữ số. Hãy cho nó dùng dòng này khi $z$ cách số không chưa đến 0,0001, và dùng chính biểu thức ở mọi chỗ khác. Và hãy viết điều đó ra.

## Cần viết ra những gì

Có những danh sách thói quen tốt dài hơn [@sandve2013]. Với một mô hình nhỏ, bốn dòng là đủ.

- *Quy tắc đi tới và bước của nó*, và nửa bước thì cho kết quả gì.
- *Chương trình và phiên bản của nó*, vì chương trình thay đổi. "Phiên bản 4.2.1" là một sự kiện, còn "bản mới nhất" thì không.
- *Những chỗ bạn đã phải giúp máy*, chẳng hạn một chỗ $0/0$ hay một con số không được rơi xuống dưới không.
- *Số mầm*, nếu có phần của may rủi. Máy tính làm ra các số ngẫu nhiên từ một số khởi đầu, gọi là số mầm, và cùng số mầm thì cho cùng lần chạy (Chương 12, Những con số nhỏ). Hãy cho cả trung bình và độ tản của nhiều lần chạy.

::: check chk:f5-16-half-the-step
Bạn chạy mô hình một cái ao với bước một ngày và cuối cùng có 412 con cá. Với nửa ngày bạn được 455, và với một phần tư ngày được 478. Bạn viết 478 được chưa? Bạn làm gì tiếp?
:::

Có thể viết chính mô hình sao cho máy đọc được, không phải gõ lại ở giữa đường không?
