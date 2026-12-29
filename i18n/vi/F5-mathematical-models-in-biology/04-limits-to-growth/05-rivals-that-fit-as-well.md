---
title: Những đối thủ khớp cũng tốt
source: content/F5-mathematical-models-in-biology/04-limits-to-growth/05-rivals-that-fit-as-well.md
source_hash: "46d5b621"
translator: agent:f5-ch04
reviewed_by: ""
---

Hãy tưởng tượng bạn đứng cạnh Carlson lúc có số đọc thứ bảy. Bạn có lượng nấm men từ giờ 0 tới giờ 6, và số cuối là 174,6 đơn vị. Có người hỏi: "Cuối cùng sẽ có bao nhiêu?" Bạn khớp một đường cong, và nó đi qua các chấm sát tới mức một nét bút chì cũng che hết độ lệch. Bạn có dám nêu một con số không?

## Bốn đường cong qua bảy chấm

Ta hãy thử với bốn đường cong. Mỗi đường có các hằng số được chọn sao cho nó lệch khỏi bảy chấm ít nhất có thể.

- **Không giới hạn.** Tăng trưởng với tốc độ không đổi, hai hằng số.
- **Logistic.** Nghiệm của mục trước, ba hằng số.
- **Đường cong Gompertz.** Benjamin Gompertz làm ra nó năm 1825 cho một mục đích khác, số người còn sống ở mỗi tuổi [@gompertz1825]. Dùng làm quy luật tăng trưởng, nó nói rằng tăng trưởng của mỗi cá thể giảm theo *logarit* của số lượng:
$$ \frac{dN}{dt} = k\,N \ln \frac{K}{N}. $$ {#eq:f5-04-gompertz}
- **Tổng dưới hình chuông.** Tăng trưởng trong mỗi giờ lúc đầu tăng rồi giảm theo đường cong hình chuông của Tập F4. Không có câu chuyện nào về sinh và chen chúc đứng sau nó. Nó có ba hằng số.

| Đường cong | Độ lệch trung bình, giờ 0 tới 6 | Dự báo cho giờ 9 | Dự báo cho giờ 18 | Mức trần |
|---|---|---|---|---|
| Không giới hạn | 2,7 | 670 | 36 300 | không có |
| Logistic | 1,8 | 417 | 653 | 657 |
| Tổng dưới hình chuông | 1,9 | 523 | 3 946 | 7 706 |
| Gompertz | 1,9 | 537 | 6 061 | 255 000 |
| *Đo được* | | *441,0* | *661,8* | |

Hãy nhìn cột thứ hai của bảng rồi nhìn cột cuối. Ba đường cong có cùng một độ lệch nhỏ, mà mức trần của chúng là 657, 7 706 và 255 000. @fig:f5-04-three-rivals vẽ chúng đi tiếp. Ở đây, đường logistic hoá ra đúng. Nhưng ở giờ 6, không có gì trong các con số bảo bạn chọn nó.

::: figure fig:f5-04-three-rivals {fig=f5-04-three-rivals width=1 alt="Hai đồ thị. Hình a, giờ 0 tới giờ 6: ba đường cong nằm chồng lên nhau qua bảy chấm đặc, từ 9,6 tới 174,6. Hình b, giờ 0 tới giờ 18, lên tới 1 000 đơn vị: cũng bảy chấm ấy và mười hai chấm rỗng nằm ngang dần ở gần 660. Đường cong liền, logistic, uốn cong và nằm ngang cùng các chấm rỗng ở 653. Đường đứt nét, tổng dưới hình chuông, và đường chấm, Gompertz, tiếp tục đi lên và ra khỏi đồ thị trong khoảng giờ 10 tới giờ 12."}
Ba đường cong chỉ khớp với bảy số đọc đầu tiên. (a) Trong những giờ này, mắt không phân biệt được chúng. (b) Cũng ba đường cong ấy, vẽ tiếp tới giờ 18. Các chấm rỗng là những số đọc mà các đường cong chưa được thấy.
:::

::: evidence ev:f5-04-early-rivals (Số liệu lúc đầu có chọn được đường cong và mức trần không?)
*Câu hỏi.* Các số đọc trước chỗ uốn có cho biết đường cong nào đúng và tăng trưởng sẽ dừng ở đâu không?

*Phương pháp.* Chúng tôi khớp ba đường cong, mỗi đường ba hằng số, với bảy số đọc đầu tiên về nấm men của Carlson [@pearl1925], theo phép bình phương tối thiểu. Rồi chúng tôi vẽ chúng tiếp tới giờ 18. Phần tính toán là của chúng tôi.

*Đối chứng.* Cũng ba đường cong ấy, khớp với cả 19 số đọc.

*Kết quả.* Trên bảy số đọc, độ lệch trung bình là 1,8, 1,9 và 1,9 đơn vị, còn mức trần khác nhau gần 400 lần. Trên cả 19 số đọc, độ lệch là 3,2 đơn vị cho đường logistic, 6,1 cho tổng dưới hình chuông và 14,5 cho Gompertz. Khi ấy các mức trần là 663, 658 và 689.

*Loại trừ.* Rằng độ lệch nhỏ trên số liệu lúc đầu cho một mức trần an toàn.

*Còn bỏ ngỏ.* Trên cả lượt nuôi, đường logistic thắng, với cái bình này. Một bình khác hay một vi sinh vật khác có thể hợp với một đường cong khác.
:::

Số liệu sau chỗ uốn cố định được mức trần, và chúng bắt đầu phân biệt các đối thủ. Trước chỗ uốn, đó gần như là cùng một đường cong, vì đường nào cũng là một sự tăng trưởng chậm lại một chút sau mỗi giờ. Khi hai hay nhiều bộ hằng số khớp tốt như nhau, ta gặp vấn đề về [[identifiability>|tính nhận dạng được]], và Chương 14, Khớp mô hình với dữ liệu, sẽ trở lại với nó.

## Khớp không phải là chứng minh

Năm 1940, nhà toán học Willy Feller xem lại bằng chứng cho định luật logistic. Raymond Pearl và những người khác đã đưa ra hết đường cong khớp này tới đường cong khớp khác. Feller lấy cùng những loại số liệu ấy và khớp những đường cong chữ S khác có ba hằng số. Chúng khớp cũng tốt như thế, dù dựa trên những ý khác về sinh học [@feller1940]. Vậy một danh sách những lần khớp tốt, dài tới đâu đi nữa, cũng không ủng hộ đường nào trong số chúng trước các đường khác.

::: principle prin:f5-04-fit-not-proof (Khớp tốt không chứng minh được một mô hình) {scope="models compared by their fit to one set of data; the weaker the test, the more rivals pass it" evidence=ev:f5-04-early-rivals}
Một mô hình khớp với số liệu cho thấy rằng nó có thể đúng. Sự khớp chỉ được tính là ủng hộ ở chỗ mà một mô hình đối thủ hẳn đã thất bại. Hãy tìm phép đo mà trên đó các đối thủ khác nhau.
:::

Feller cũng nói phải tìm ở đâu. Hãy thay đổi điều kiện, rồi xem đường cong có dời đi như câu chuyện đằng sau nó nói hay không.

## Thay đổi điều kiện

Oscar Richards làm điều này với nấm men năm 1928. Nếu có thứ gì đó trong bình làm tăng trưởng dừng lại, thì tăng trưởng phải tiếp tục khi chất lỏng được thay đi thay lại.

::: evidence ev:f5-04-fresh-medium (Nấm men có dừng lại khi chất lỏng luôn tươi mới không?)
*Câu hỏi.* Mức trần là tính chất của nấm men hay của chất lỏng xung quanh nó?

*Phương pháp.* Richards nuôi nấm men trong một chất lỏng được giữ gần như không đổi nhờ tiếp thêm chất lỏng mới [@richards1928]. Chúng tôi chỉ đọc được phần tóm tắt của bài báo, không đọc được các bảng của nó.

*Đối chứng.* Nấm men trong chất lỏng không được thay.

*Kết quả.* Trong chất lỏng không thay, tăng trưởng chậm lại khi chất thải của nấm men, chủ yếu là alcohol, đã tích lại, từ khoảng 1 miligam nấm men trong mỗi xentimét khối. Trong chất lỏng tươi mới, nấm men tiếp tục lớn với tốc độ không đổi. Richards gọi sự tăng trưởng ấy là "có tiềm năng không giới hạn".

*Loại trừ.* Một con số cố định mà ở đó nấm men tự dừng lại.

*Còn bỏ ngỏ.* Chất lỏng tươi mới vừa mang chất thải đi vừa đem thức ăn tới. Phần tóm tắt nói rằng chất thải tới trước. Để phân biệt hai điều ấy, bạn sẽ thêm alcohol mà không lấy bớt thức ăn.
:::

Điều này đáng giá hơn mười đường cong được khớp. Nó nói dấu ngoặc $1 - N/K$ thay cho cái gì trong bình. Đó không phải là chỗ. Đó là một chất lỏng mà chính nấm men làm cho xấu đi.

## Đường thẳng có phổ biến không?

Còn các loài vật hoang dã thì sao? Richard Sibly và các cộng sự lấy 1 780 bộ số liệu về thú, chim, cá và côn trùng, được đếm năm này qua năm khác [@sibly2005]. Trong phần lớn các bộ ấy, tăng trưởng của mỗi con vật đúng là giảm khi đông thêm. Nhưng đường ấy không thẳng. Nó giảm nhanh khi số con còn ít, rồi càng lúc càng chậm. (Chúng tôi đọc phần tóm tắt của bài báo.) Với một loài như vậy, phương trình logistic cho nhịp đi sai, kể cả khi hai đầu của nó đúng. Đường thẳng là một phỏng đoán ban đầu tốt, chứ không phải một định luật của sự sống.

::: check chk:f5-04-which-hour
Hãy nhìn @fig:f5-04-three-rivals (b). Giờ nào là giờ sớm nhất mà bạn phân biệt được đường đứt nét với đường liền, nếu các số đọc của bạn có thể sai 10 đơn vị? Điều đó nói gì về lúc nên thôi đo?
:::
