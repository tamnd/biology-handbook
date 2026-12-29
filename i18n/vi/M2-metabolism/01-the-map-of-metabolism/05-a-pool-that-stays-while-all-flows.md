---
title: Bể giữ nguyên mà mọi thứ chảy qua
source: content/M2-metabolism/01-the-map-of-metabolism/05-a-pool-that-stays-while-all-flows.md
source_hash: "13320295"
translator: agent:m2-ch01
reviewed_by: ""
---

Hãy mở vòi nước của bồn tắm và kéo nút xả ra một chút. Sau một lúc, nước đứng ở một mức, và nó có thể đứng ở đó cả buổi chiều. Có phải vẫn là nước ấy không? Bạn biết là không. Mức nước không cho bạn biết gì về dòng chảy. Để biết về dòng chảy, bạn có thể nhỏ một giọt mực vào và xem màu còn lại bao lâu.

Glucose trong máu bạn là một bồn nước như thế. Nó được đo ở hàng triệu người mỗi ngày, và ở một người khoẻ mạnh nó ở trong những giới hạn hẹp suốt nhiều giờ. Từ đó người ta có thể tưởng rằng glucose nằm đấy và chờ. Vậy ta hãy hỏi một phân tử ở lại bao lâu.

Lượng của một chất chuyển hoá trong một tế bào, trong máu hay trong cả cơ thể gọi là *bể* của nó. Khi lượng chảy vào bằng lượng chảy ra, bể giữ nguyên cỡ, và ta nói nó ở trạng thái ổn định. *Thời gian luân chuyển* của một bể ổn định là cỡ của bể chia cho dòng chảy qua nó.
$$ \text{thời gian luân chuyển} = \frac{\text{cỡ của bể}}{\text{dòng chảy qua bể}} $$

::: example ex:m2-01-glucose-in-the-blood (Glucose ở lại trong máu bao lâu?)
*Cái bể.* Máu của một người nặng 70 kilôgam chứa khoảng 4 gam glucose [@wasserman2009]. Đó là một thìa cà phê.

*Dòng chảy.* Ở mười hai người tình nguyện khoẻ mạnh đã không ăn trong mười hai giờ, gan và thận cùng đưa ra 2,42 miligam glucose mỗi phút cho mỗi kilôgam cơ thể [@reinauer1990]. Một lượng bằng như thế rời khỏi máu, vì mức glucose giữ nguyên. Với 70 kilôgam, ta có $70 \times 2.42 \approx 169$ miligam mỗi phút, hay khoảng 10 gam mỗi giờ.

*Thời gian.* $4000/169 \approx 24$ phút.

*Đọc lại kết quả.* Trong lúc bạn ngồi đọc 24 phút, bốn gam đi vào và bốn gam đi ra. Mức glucose không nhúc nhích, và phần lớn các phân tử đã là những phân tử khác.

*Một giới hạn của phép tính.* Glucose cũng lọt ra khoảng giữa các tế bào của mô rồi trở lại. Nếu ta tính cả chỗ nước ấy, bể lớn hơn vài lần, và thời gian dài hơn cũng bấy nhiêu lần. Dòng chảy thì không đổi vì chuyện này.
:::

Điều đó trả lời câu hỏi thứ hai trong phần dự đoán của bạn: vài phút, chứ không phải vài giờ hay vài ngày.

## Không phải một hàng người chờ mà là một cái bát

Nếu các phân tử đứng xếp hàng, những phân tử được đánh dấu sẽ cùng rời đi sau 24 phút. Chúng không làm thế. Máu được khuấy đều, và mỗi phân tử có cùng cơ hội là phân tử kế tiếp đi ra, dù nó mới vào một phút trước hay một giờ trước. @fig:m2-01-pool cho thấy điều gì xảy ra sau đó.

::: figure fig:m2-01-pool {fig=m2-01-pool width=1 alt="Ba cái chậu có cùng mức nước, lúc đầu, sau 24 phút và sau 48 phút. Một mũi tên đi vào ở góc trên bên trái của mỗi chậu, ghi 10 gam mỗi giờ, và một mũi tên cùng cỡ đi ra ở góc dưới bên phải. Mỗi chậu chứa 20 đĩa tròn. Lúc đầu cả 20 đĩa đều đặc, sau 24 phút có 7 đĩa đặc và 13 đĩa rỗng, sau 48 phút có 3 đĩa đặc và 17 đĩa rỗng."}
Một cái bể ở ba thời điểm. Các đĩa đặc là những phân tử glucose đã có mặt lúc đầu. Số đĩa vẫn là 20, còn số đĩa đặc ít dần. Sau một thời gian luân chuyển còn lại khoảng 37 phần trăm trong số đó, và sau hai lần như thế còn khoảng 14 phần trăm.
:::

Từ một bể được khuấy đều, một phần cố định rời đi trong mỗi phút. Đó là quy tắc của [[half-life|thời gian bán huỷ]] trong tập F2. Khi thời gian luân chuyển là $T$, phần còn lại của các phân tử ban đầu sau một thời gian $t$ là
$$ \frac{N(t)}{N(0)} = e^{-t/T}. $$

Ở $t = T$ giá trị này là $e^{-1} \approx 0.37$. Một nửa đã đi sớm hơn, ở $t_{1/2} = 0.693\,T$. Với glucose trong máu thì đó là khoảng 16 phút. Hãy tách bạch hai thời gian này khi bạn đọc một bài báo, vì có tác giả in cái này và có tác giả in cái kia.

::: check chk:m2-01-two-times
Một bể có thời gian bán huỷ là 10 giờ. Thời gian luân chuyển của nó là bao nhiêu? Phần nào của các phân tử ban đầu còn lại sau 20 giờ?
:::

::: estimate est:m2-01-atp-turnover (Một phân tử ATP tồn tại bao lâu?)
*Cái bể.* Tập C1 cho khoảng 50 gam ATP trong cả cơ thể.

*Dòng chảy.* Hàng chục kilôgam được làm ra và dùng hết trong một ngày, xấp xỉ khối lượng của cơ thể. Hãy lấy 65 kilôgam, con số trong tập C1 [@rich2003]. Chương 2, ATP chi trả cho công việc, tính lại nó và tìm được một con số nhỏ hơn với những giả thiết khác.

*Thời gian.* Một ngày có 1 440 phút. Dòng chảy là $65000/1440 \approx 45$ gam mỗi phút, nên bể thay hết trong $50/45 \approx 1.1$ phút. Với một nửa dòng chảy thì sẽ là hơn hai phút một chút.

*Điều này nói gì.* Câu trả lời là "một hoặc hai phút", và không chính xác hơn thế. Như vậy là đủ để thấy rằng ATP không phải một cái kho. Nếu không có ATP mới, bể sẽ cạn trước khi bạn đọc xong trang này.
:::

## Cỡ của một bể che giấu dòng chảy của nó

Hai bồn tắm có cùng mức nước có thể có một dòng nhỏ giọt hay một dòng thác chảy qua. Cũng thế, hai người có thể có cùng mức glucose trong máu, một người đang ngủ và một người đang đạp xe. Trong đôi chân đang làm việc có nhiều glucose chảy vào hơn hẳn, và gan đưa ra nhiều hơn. Nếu hai dòng cùng tăng, mức glucose giữ nguyên.

Từ đó có một quy tắc để đọc số liệu. Một xét nghiệm máu cho thấy một cái bể. Một mức cao có thể nghĩa là có nhiều hơn đi vào, hoặc có ít hơn đi ra, và con số không nói là trường hợp nào. Muốn biết, phải có người đo một dòng chảy.

Một bể cũng không tự giữ mình. Nếu dòng glucose vào lớn hơn dòng ra 10 phần trăm, 4 gam ấy sẽ tăng gấp đôi trong khoảng bốn giờ. Điều đó không xảy ra là nhờ các cơ chế điều khiển, mà tập A2 gọi là [[homeostasis>|cân bằng nội môi]]. Chương 15, Một cơ thể, nhiều cơ quan, cho thấy chúng làm việc.

::: check chk:m2-01-level-and-flow
Mức của một chất chuyển hoá trong tế bào tăng gấp đôi sau khi dùng một loại thuốc. Một tờ báo viết: "Thuốc làm cho tế bào sản xuất gấp đôi." Hãy đưa ra một cách giải thích khác, và nói phải đo điều gì.
:::

Nhưng làm sao người ta biết được có 2,42 miligam chảy qua, khi mức glucose đứng yên và mọi phân tử glucose đều như nhau? Người ta cần một thứ mực cư xử y hệt glucose về mọi mặt. Vào những năm 1930, một thứ mực như thế đã được tìm ra.
