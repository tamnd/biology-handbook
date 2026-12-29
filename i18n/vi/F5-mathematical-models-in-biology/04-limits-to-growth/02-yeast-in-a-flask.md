---
title: Nấm men trong bình
source: content/F5-mathematical-models-in-biology/04-limits-to-growth/02-yeast-in-a-flask.md
source_hash: "40ae84f6"
translator: agent:f5-ch04
reviewed_by: ""
---

Không lâu trước năm 1913, một nhà nghiên cứu tên là T. Carlson cho một ít nấm men bánh mì (*Saccharomyces cerevisiae*) vào dịch mạch nha, thứ nước ngọt dùng để làm bia. Mỗi giờ Carlson lấy một mẫu, quay nó trong máy li tâm và đọc xem bao nhiêu nấm men dồn lại ở đáy [@carlson1913]. Raymond Pearl in lại các con số ấy năm 1925, với một đường cong trơn đi qua các chấm [@pearl1925], và ngày nay các thầy cô vẫn còn dùng chúng.

Đây là mười trong mười chín số đọc, theo đơn vị trong bảng của Pearl:

| Giờ | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|
| Nấm men | 9,6 | 29,0 | 71,1 | 174,6 | 350,7 | 513,3 | 594,8 | 640,8 | 655,9 | 661,8 |

Bảng của Pearl gọi các bước là ngày. Những bản in khác của cùng các con số ấy ghi là giờ, và chỉ có giờ mới hợp với những gì ta biết về nấm men, vốn nhân đôi ở đây trong khoảng 1,3 giờ. Chúng tôi không được thấy bản in đầu tiên năm 1913, và đọc các bước là giờ.

## Hỏi số liệu đúng câu cần hỏi

Lượng nấm men tăng tới khoảng 660 rồi ở lại đó. Quy luật nào có mức trần cũng làm được như thế. Phương trình logistic nói nhiều hơn, và phần nói thêm ấy mới là cái ta nên thử. Hãy chia @eq:f5-04-logistic cho $N$:

$$ \frac{1}{N}\,\frac{dN}{dt} = r - \frac{r}{K}\,N. $$ {#eq:f5-04-per-head}

Vế trái là tăng trưởng *của mỗi đơn vị nấm men*, tức lượng thay đổi trong một giờ tính thành phần của lượng đang có. Vế phải là một đường thẳng theo $N$. Nó bắt đầu ở $r$ khi $N$ nhỏ, và chạm số không ở $N = K$. Vậy phép thử không cần đường cong nào theo thời gian. Hãy vẽ tăng trưởng của mỗi đơn vị theo lượng nấm men, rồi xem các chấm có nằm trên một đường thẳng đi xuống hay không.

Bạn làm bằng tay được. Trong giờ từ 5 tới 6, nấm men đi từ 119,1 tới 174,6. Lượng thay đổi là 55,5. Lượng trung bình trong giờ ấy là 146,9. Vậy mỗi đơn vị tăng thêm $55.5 / 146.9 = 0.38$ trong một giờ. Bạn hãy tự điền cột cuối:

| Trong giờ | Từ | Tới | Thay đổi | Lượng trung bình | Mỗi đơn vị, mỗi giờ |
|---|---|---|---|---|---|
| 1 tới 2 | 18,3 | 29,0 | 10,7 | 23,7 | 0,45 |
| 5 tới 6 | 119,1 | 174,6 | 55,5 | 146,9 | 0,38 |
| 8 tới 9 | 350,7 | 441,0 | 90,3 | 395,9 | 0,23 |
| 12 tới 13 | 594,8 | 629,4 | 34,6 | 612,1 | 0,06 |

::: evidence ev:f5-04-yeast-line (Tăng trưởng của mỗi đơn vị nấm men có giảm theo đường thẳng không?)
*Câu hỏi.* Khi trong bình có nhiều nấm men hơn, tăng trưởng của mỗi đơn vị nấm men có thấp hơn không, và nó có giảm theo đường thẳng không?

*Phương pháp.* Lấy mười chín số đọc theo giờ của Carlson [@carlson1913], như Pearl đã in [@pearl1925]. Với mỗi giờ trong 18 giờ, chia lượng thay đổi cho lượng trung bình, rồi vẽ kết quả theo lượng trung bình.

*Đối chứng.* Nếu sự chen chúc không có tác dụng gì, các chấm sẽ nằm trên một đường ngang.

*Kết quả.* Các chấm giảm từ 0,62 mỗi giờ trong giờ đầu xuống 0,003 trong giờ cuối. Đường thẳng theo phép bình phương tối thiểu bắt đầu ở 0,53 mỗi giờ và chạm số không ở 666 đơn vị. Các chấm của năm giờ đầu tản rộng quanh nó, từ 0,40 tới 0,62. Các chấm về sau nằm sát đường.

*Loại trừ.* Một tốc độ tăng trưởng không đổi, và vì thế cả sự tăng trưởng không giới hạn.

*Còn bỏ ngỏ.* Đây chỉ là một bình. Các số đọc không nói cái gì kìm nấm men lại: thức ăn, chỗ, hay chất thải của chính nó. Và một đường hơi cong cũng sẽ khớp tốt như thế.
:::

Hãy nhớ kiểu đồ thị ở @fig:f5-04-yeast-per-head, vì bạn vẽ được nó từ bất kì hai cột thời gian và số lượng nào. Hai đầu của đường thẳng là hai con số của mô hình, tức các [[model-parameter|tham số]] của nó. Từ đây trở đi, ta dùng $r = 0.53$ mỗi giờ và $K = 665$ đơn vị.

::: figure fig:f5-04-yeast-per-head {fig=f5-04-yeast-per-head width=0.95 alt="Một đồ thị với 18 chấm. Trục ngang là lượng nấm men trung bình trong giờ ấy, từ 0 tới 700. Trục đứng là tăng trưởng của mỗi đơn vị nấm men trong một giờ, từ 0 tới 0,7. Các chấm bắt đầu trong khoảng 0,40 tới 0,62 khi lượng còn nhỏ rồi hạ dần về phía dưới bên phải, với 0,38 ở 216, 0,23 ở 396 và gần không từ 640 trở đi. Một đường thẳng hạ từ 0,53 ở số không xuống tới không ở 666. Hai đầu của nó ghi r và K."}
Tăng trưởng của mỗi đơn vị nấm men theo lượng nấm men, cho từng giờ trong bình nuôi của Carlson. Đường thẳng được khớp với các chấm. Chỗ nó gặp trục đứng cho bạn $r$, và chỗ nó gặp mức không tăng trưởng cho bạn $K$.
:::

## Vì sao các chấm đầu tản ra

Các chấm bên trái nằm xa đường thẳng. Một chấm cao hơn đường 0,10, một chấm khác thấp hơn 0,08. Lúc đầu có ít thứ để đo. Đọc sai một đơn vị ở số 18,3 đã làm hai chấm bên cạnh dời đi khoảng 0,05. Cũng sai số ấy ở gần 600 chỉ làm chúng dời chưa tới 0,002. Vậy những chấm cho bạn biết $r$ là những chấm tệ nhất, còn những chấm cho bạn biết $K$ là những chấm tốt nhất. Chương 14, Khớp mô hình với dữ liệu, chỉ cách cho mỗi chấm một trọng số xứng với nó.

::: check chk:f5-04-per-head
Trong giờ từ 9 tới 10, nấm men đi từ 441,0 tới 513,3. Hãy tính tăng trưởng của mỗi đơn vị, và so nó với đường thẳng ở lượng ấy.
:::

::: check chk:f5-04-other-shapes
Hãy vẽ tay xem đồ thị trông ra sao (a) cho nấm men không có giới hạn nào, và (b) cho nấm men lớn hết tốc độ tới khi thức ăn cạn rồi dừng ngay lập tức.
:::
