---
title: Hai loại đường và một quãng ngừng
source: content/G2-molecular-biology/10-gene-control-in-bacteria/01-two-sugars-and-a-pause.md
source_hash: "93607aa0"
translator: agent:g2-ch10
reviewed_by: ""
---

Hãy nhìn một bình nước dùng ấm có vi khuẩn trong đó. Ban đầu nó trong. Giờ này qua giờ khác nó đục dần, vì mỗi tế bào làm tán xạ một chút ánh sáng, mà tế bào thì ngày càng nhiều. Phần ánh sáng mất đi trên đường xuyên qua cho biết có bao nhiêu tế bào. Số đo này là *mật độ quang*, và nó không có đơn vị.

Năm 2011, Ekaterina Mostovenko và cộng sự theo dõi một bình như thế. Các tế bào là *Escherichia coli* K-12, vi khuẩn của phần lớn chương này. Trong nước có các muối, \qty{0.5}{g/L} glucose và \qty{1.5}{g/L} lactose. Lactose là đường của sữa: một galactose nối với một glucose. @fig:g2-10-two-phases cho thấy diễn biến.

::: figure fig:g2-10-two-phases {fig=g2-10-two-phases width=1 alt="Mật độ quang trên một trục chia theo từng lần gấp đôi, từ 0,1 đến 3, theo số giờ, từ 3 giờ trước lúc ngừng đến 4 giờ sau khi bắt đầu ngừng. Đường vẽ đi lên thẳng tới 0,6, nằm ngang khoảng nửa giờ trong một dải tô nhạt, rồi lại đi lên và kết thúc nằm ngang gần 2,3. Đoạn lên đầu ghi glucose, đoạn lên sau ghi lactose."}
Sinh trưởng thành hai pha trên glucose và lactose. Độ cao của chỗ ngừng, độ dài của nó và điểm cuối của sinh trưởng là các giá trị đo được [@mostovenko2011]. Các đoạn dốc nối chúng là vẽ ra, không phải đo được.
:::

Bình đục dần cho tới khoảng 0,6. Rồi nó đứng yên, trong 20 đến 30 phút. Rồi nó lại đục thêm, và kết thúc gần 2,3. Các tác giả cũng đo glucose, và glucose cạn đúng lúc bắt đầu ngừng [@mostovenko2011]. Vậy các tế bào ăn glucose trước, và chỉ ăn lactose khi glucose đã hết.

Monod gọi hiện tượng này là *diauxie*, từ hai từ Hi Lạp có nghĩa là lớn lên hai lần. Ông đã thấy nó với những cặp đường khác, và học được từ đó một quy tắc. Có những loại đường luôn được ăn trước. Những loại khác phải chờ [@blaiseau2021; @monod1949].

## Mỗi loại đường có trả đủ cho phần lớn lên của nó không?

Nếu đoạn lên thứ nhất sống nhờ glucose và đoạn thứ hai nhờ lactose, thì mỗi đoạn phải dừng khi loại đường của nó cạn. Đó là một khẳng định có con số trong đó.

::: example ex:g2-10-yield-per-gram (Phần lớn lên từ mỗi gam)
*Đoạn lên thứ nhất.* Các tế bào đạt 0,6 trên \qty{0.5}{g/L} glucose: $0.6/0.5 = 1.2$ cho mỗi gam trong một lít.

*Đoạn lên thứ hai.* Chúng đi từ 0,6 tới 2,3 trên \qty{1.5}{g/L} lactose: $(2.3 - 0.6)/1.5 = 1.13$ cho mỗi gam trong một lít.

*Điều rút ra.* Hai loại đường cho gần như cùng một phần lớn lên từ mỗi gam. Điều đó khớp với bức tranh rằng mỗi đoạn lên kết thúc khi đường của nó hết.
:::

## Tế bào thiếu cái gì

Lactose là thức ăn tốt, và nó có mặt từ phút đầu tiên. Vậy sao phải chờ? Tế bào chỉ dùng được lactose khi có đúng những protein cần thiết. Một là protein mang trong màng tế bào cho lactose đi vào, tức *permease* LacY. Hai là enzyme cắt lactose thành hai nửa, *beta-galactosidase*, hay LacZ. Các gene là *lacZ* và *lacY*, viết nghiêng, còn các protein LacZ và LacY thì viết đứng.

Một tế bào sống bằng glucose hầu như không có LacZ. Trong lúc ngừng nó làm ra protein ấy, và chỉ khi đó nó mới ăn được. Vậy quãng ngừng là thời gian mà các protein mới cần. Ta nói enzyme ấy được *cảm ứng*.

Năm 1940 có thể có hai bức tranh. Trong bức thứ nhất, lactose là một cái khuôn: nó ép một protein có sẵn thành hình dạng của enzyme. Trong bức thứ hai, tế bào đã biết cách làm ra enzyme, và lactose chỉ ra hiệu bắt đầu. Trong bức thứ hai có những gene cho enzyme, và có cái gì đó giữ chúng đóng lại. Các thể đột biến ở mục sau quyết định giữa hai bức tranh.

Trước hết hãy tự mình thấy rằng các protein thay đổi ở quãng ngừng. Các tác giả lấy tế bào ra khỏi bình ở từng giai đoạn, cắt mọi protein thành mảnh và cân các mảnh trong một máy khối phổ. Độ cao của tín hiệu cho biết gần đúng có bao nhiêu protein mỗi loại. Họ làm việc này cho 947 protein, và cả bảng được công bố mở.

::: lab lab:g2-10-glucose-or-lactose (Glucose hay lactose?) {kind=data data=glucose-lactose-diauxie hazard=0 minutes=50}
*Câu hỏi.* Những protein nào chiếm phần lớn hơn trong tế bào sau khi chuyển sang lactose?

*Tiên đoán của bạn.* RpoB là một phần của RNA polymerase, và tế bào nào cũng cần nó, dù ăn gì. LacZ cắt lactose. Với mỗi protein, hãy vẽ phần của nó trong toàn bộ protein thay đổi ra sao, từ một giờ trước lúc ngừng tới một giờ sau.

*Cách làm.* Đây là ba cột từ lần chạy thứ nhất trong ba lần. Phút 0 là lúc bắt đầu ngừng.

| Phút | Cả 947 protein ($10^9$) | LacZ ($10^6$) | RpoB ($10^6$) |
| --- | --- | --- | --- |
| -90 | 54,9 | 102 | 344 |
| -30 | 50,1 | 73 | 348 |
| 0 | 41,2 | 91 | 256 |
| 10 | 39,8 | 106 | 251 |
| 20 | 29,2 | 80 | 185 |
| 30 | 33,9 | 174 | 211 |
| 40 | 29,8 | 146 | 200 |
| 60 | 30,8 | 174 | 174 |
| 90 | 28,5 | 180 | 152 |

1. Tổng của mọi tín hiệu giảm từ hàng này sang hàng khác, vì các mẫu không chứa cùng một lượng protein. Vậy hãy chia tín hiệu của LacZ và của RpoB cho tổng của hàng. Viết kết quả theo phần nghìn.
2. Vẽ cả hai phần ấy theo phút.
3. Lấy trung bình của ba hàng đầu và của bốn hàng cuối. Mỗi phần thay đổi bao nhiêu lần?
4. Mở bảng đầy đủ trong thư mục dữ liệu. Tìm thêm ba protein tăng ít nhất gấp đôi trong cả ba lần chạy. Tra số của từng protein trong cơ sở dữ liệu UniProt. Chúng làm gì?

*Điều gì có thể sai.* Tín hiệu không phải là số đếm phân tử. Có những mảnh của một protein bay tốt hơn mảnh khác, và một protein khác có thể ẩn dưới cùng tín hiệu. Một protein có mặt nhưng quá yếu thì đọc ra không.

*Tiếp theo.* Làm lần chạy thứ ba ở @exr:g2-10-run-three.
:::

Bạn sẽ thấy LacZ tăng khoảng ba lần trong lần chạy này, còn RpoB hầu như không đổi. Tế bào đã thay đổi thứ làm nên nó.

Bài báo đưa ra gần 16 lần cho chính enzyme ấy. Chúng tôi không tìm lại được con số đó từ bảng công bố mở, nơi ba lần chạy cho các hệ số 3,0, 1,7 và 2,2. Các phương pháp khác tìm ra khoảng một nghìn lần ở tế bào đang lớn (@sec:glucose-has-the-first-word). Một tín hiệu yếu không bao giờ về tới không khiến một thay đổi lớn trông nhỏ đi, và đây có thể là một phần lí do. Vậy hãy dùng bảng để biết *hướng* của sự thay đổi, chứ không phải độ lớn của nó.

::: check chk:g2-10-only-lactose
Bạn chuyển tế bào từ một bình có glucose sang một bình chỉ có lactose. Rồi bạn chuyển tế bào từ một bình mà ở đó chúng đã ăn lactose mười thế hệ sang bình chỉ có lactose. Trong trường hợp nào bạn chờ đợi một quãng ngừng?
:::

::: check chk:g2-10-longer-pause
Bạn thêm một chất chặn mọi việc làm ra protein, đúng lúc glucose cạn. Đoạn lên thứ hai sẽ ra sao? Bạn chờ đợi điều gì nếu lactose hoạt động như một cái khuôn trên những protein đã có sẵn?
:::
